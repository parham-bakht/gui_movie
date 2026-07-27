import customtkinter as ctk
import requests
from PIL import Image, ImageTk
import io
import webbrowser

# Set appearance mode and color theme
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

class MovieApp(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.title("Movie Database")
        self.geometry("1200x800")
        self.minsize(1000, 700)
        
        # Configure grid layout
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        
        # Create main frames
        self.create_header_frame()
        self.create_content_frame()
        self.create_footer_frame()
        
        # Load movie data
        self.load_movies()
    
    def create_header_frame(self):
        """Create header frame with title and search"""
        self.header_frame = ctk.CTkFrame(self, corner_radius=0)
        self.header_frame.grid(row=0, column=0, columnspan=2, sticky="ew")
        self.header_frame.grid_rowconfigure(0, weight=1)
        self.header_frame.grid_columnconfigure(0, weight=1)
        
        # Title
        self.title_label = ctk.CTkLabel(
            self.header_frame,
            text="🎬 Movie Database",
            font=ctk.CTkFont(size=32, weight="bold")
        )
        self.title_label.grid(row=0, column=0, padx=20, pady=20, sticky="w")
        
        # Search entry
        self.search_entry = ctk.CTkEntry(
            self.header_frame,
            placeholder_text="Search movies...",
            font=ctk.CTkFont(size=16),
            height=40
        )
        self.search_entry.grid(row=0, column=1, padx=20, pady=20, sticky="ew")
        
        # Search button
        self.search_button = ctk.CTkButton(
            self.header_frame,
            text="Search",
            command=self.search_movies,
            width=100,
            height=40
        )
        self.search_button.grid(row=0, column=2, padx=10, pady=20)
    
    def create_content_frame(self):
        """Create main content area with movie display"""
        self.content_frame = ctk.CTkFrame(self)
        self.content_frame.grid(row=1, column=0, columnspan=2, sticky="nsew")
        self.content_frame.grid_rowconfigure(0, weight=1)
        self.content_frame.grid_columnconfigure(0, weight=1)
        
        # Movie info frame
        self.movie_info_frame = ctk.CTkFrame(self.content_frame, corner_radius=15)
        self.movie_info_frame.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")
        self.movie_info_frame.grid_rowconfigure(0, weight=1)
        self.movie_info_frame.grid_columnconfigure(0, weight=1)
        
        # Poster frame
        self.poster_frame = ctk.CTkFrame(self.movie_info_frame, corner_radius=10)
        self.poster_frame.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")
        self.poster_frame.grid_rowconfigure(0, weight=1)
        self.poster_frame.grid_columnconfigure(0, weight=1)
        
        # Poster label
        self.poster_label = ctk.CTkLabel(
            self.poster_frame,
            text="Loading...",
            font=ctk.CTkFont(size=14)
        )
        self.poster_label.grid(row=0, column=0, padx=10, pady=10)
        
        # Movie details frame
        self.details_frame = ctk.CTkFrame(self.movie_info_frame, corner_radius=10)
        self.details_frame.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")
        self.details_frame.grid_rowconfigure(0, weight=1)
        self.details_frame.grid_columnconfigure(0, weight=1)
        
        # Title
        self.title_label = ctk.CTkLabel(
            self.details_frame,
            text="",
            font=ctk.CTkFont(size=28, weight="bold"),
            text_color="#00d4ff"
        )
        self.title_label.grid(row=0, column=0, padx=20, pady=(20, 10), sticky="w")
        
        # Rating
        self.rating_label = ctk.CTkLabel(
            self.details_frame,
            text="",
            font=ctk.CTkFont(size=20),
            text_color="#ffd700"
        )
        self.rating_label.grid(row=1, column=0, padx=20, pady=5, sticky="w")
        
        # Year
        self.year_label = ctk.CTkLabel(
            self.details_frame,
            text="",
            font=ctk.CTkFont(size=16)
        )
        self.year_label.grid(row=2, column=0, padx=20, pady=5, sticky="w")
        
        # Country
        self.country_label = ctk.CTkLabel(
            self.details_frame,
            text="",
            font=ctk.CTkFont(size=16)
        )
        self.country_label.grid(row=3, column=0, padx=20, pady=5, sticky="w")
        
        # Genres
        self.genres_label = ctk.CTkLabel(
            self.details_frame,
            text="",
            font=ctk.CTkFont(size=16)
        )
        self.genres_label.grid(row=4, column=0, padx=20, pady=5, sticky="w")
        
        # Description placeholder
        self.description_label = ctk.CTkLabel(
            self.details_frame,
            text="",
            font=ctk.CTkFont(size=14),
            wraplength=400
        )
        self.description_label.grid(row=5, column=0, padx=20, pady=20, sticky="w")
        
        # Images gallery frame
        self.gallery_frame = ctk.CTkFrame(self.content_frame, corner_radius=15)
        self.gallery_frame.grid(row=0, column=1, padx=20, pady=20, sticky="nsew")
        self.gallery_frame.grid_rowconfigure(0, weight=1)
        self.gallery_frame.grid_columnconfigure(0, weight=1)
        
        # Gallery title
        self.gallery_title = ctk.CTkLabel(
            self.gallery_frame,
            text="📸 Screenshots",
            font=ctk.CTkFont(size=20, weight="bold")
        )
        self.gallery_title.grid(row=0, column=0, padx=20, pady=10, sticky="w")
        
        # Images container
        self.images_container = ctk.CTkScrollableFrame(
            self.gallery_frame,
            label_text="",
            corner_radius=10
        )
        self.images_container.grid(row=1, column=0, padx=20, pady=10, sticky="nsew")
        self.images_container.grid_rowconfigure(0, weight=1)
        self.images_container.grid_columnconfigure(0, weight=1)
    
    def create_footer_frame(self):
        """Create footer frame with navigation"""
        self.footer_frame = ctk.CTkFrame(self, corner_radius=0)
        self.footer_frame.grid(row=2, column=0, columnspan=2, sticky="ew")
        self.footer_frame.grid_rowconfigure(0, weight=1)
        self.footer_frame.grid_columnconfigure(0, weight=1)
        
        # Previous button
        self.prev_button = ctk.CTkButton(
            self.footer_frame,
            text="← Previous",
            command=self.previous_movie,
            width=120,
            height=40
        )
        self.prev_button.grid(row=0, column=0, padx=20, pady=10)
        
        # Movie counter
        self.counter_label = ctk.CTkLabel(
            self.footer_frame,
            text="Movie 1 of 100",
            font=ctk.CTkFont(size=14)
        )
        self.counter_label.grid(row=0, column=1, padx=20, pady=10)
        
        # Next button
        self.next_button = ctk.CTkButton(
            self.footer_frame,
            text="Next →",
            command=self.next_movie,
            width=120,
            height=40
        )
        self.next_button.grid(row=0, column=2, padx=20, pady=10)
    
    def load_movies(self):
        """Load movies from API"""
        try:
            link = "https://moviesapi.ir/api/v1/movies"
            response = requests.get(link)
            data = response.json()
            
            self.movies = data["data"]
            self.current_movie_index = 0
            
            self.update_movie_display()
        except Exception as e:
            self.title_label.configure(text="Error Loading Movies")
            self.description_label.configure(text=f"Error: {str(e)}")
    
    def update_movie_display(self):
        """Update the movie display with current movie"""
        if not self.movies:
            return
        
        movie = self.movies[self.current_movie_index]
        
        # Update title
        self.title_label.configure(text=movie["title"])
        
        # Update rating
        self.rating_label.configure(text=f"⭐ IMDb Rating: {movie['imdb_rating']}")
        
        # Update year
        self.year_label.configure(text=f"📅 Year: {movie['year']}")
        
        # Update country
        self.country_label.configure(text=f"🌍 Country: {movie['country']}")
        
        # Update genres
        genres = ", ".join(movie["genres"])
        self.genres_label.configure(text=f"🎭 Genres: {genres}")
        
        # Update description
        description = f"This is a movie from {movie['country']} released in {movie['year']}. "
        description += f"It has an IMDb rating of {movie['imdb_rating']} and belongs to the genres: {genres}."
        self.description_label.configure(text=description)
        
        # Update counter
        self.counter_label.configure(text=f"Movie {self.current_movie_index + 1} of {len(self.movies)}")
        
        # Load poster
        self.load_poster(movie["poster"])
        
        # Load images gallery
        self.load_images(movie["images"])
    
    def load_poster(self, poster_url):
        """Load and display movie poster"""
        try:
            response = requests.get(poster_url)
            image = Image.open(io.BytesIO(response.content))
            
            # Resize image to fit frame
            max_width = 400
            max_height = 600
            image.thumbnail((max_width, max_height), Image.Resampling.LANCZOS)
            
            self.photo = ImageTk.PhotoImage(image)
            self.poster_label.configure(image=self.photo)
        except Exception as e:
            self.poster_label.configure(text="Image not available")
    
    def load_images(self, images):
        """Load and display images gallery"""
        # Clear existing images
        for widget in self.images_container.winfo_children():
            widget.destroy()
        
        # Create image frames
        for i, image_url in enumerate(images[:6]):  # Limit to 6 images
            image_frame = ctk.CTkFrame(self.images_container, corner_radius=10)
            image_frame.grid(row=0, column=i, padx=10, pady=10, sticky="nsew")
            image_frame.grid_rowconfigure(0, weight=1)
            image_frame.grid_columnconfigure(0, weight=1)
            
            try:
                response = requests.get(image_url)
                image = Image.open(io.BytesIO(response.content))
                
                # Resize image
                max_width = 200
                max_height = 150
                image.thumbnail((max_width, max_height), Image.Resampling.LANCZOS)
                
                photo = ImageTk.PhotoImage(image)
                
                image_label = ctk.CTkLabel(
                    image_frame,
                    image=photo,
                    text=""
                )
                image_label.grid(row=0, column=0, padx=5, pady=5)
                
                # Store reference to prevent garbage collection
                image_label.image = photo
            except Exception as e:
                error_label = ctk.CTkLabel(
                    image_frame,
                    text="Image not available",
                    font=ctk.CTkFont(size=12)
                )
                error_label.grid(row=0, column=0, padx=5, pady=5)
    
    def search_movies(self):
        """Search for movies by title"""
        search_term = self.search_entry.get().strip()
        if not search_term:
            return
        
        try:
            link = f"https://moviesapi.ir/api/v1/movies?title={search_term}"
            response = requests.get(link)
            data = response.json()
            
            self.movies = data["data"]
            self.current_movie_index = 0
            
            if self.movies:
                self.update_movie_display()
            else:
                self.title_label.configure(text="No Results Found")
                self.description_label.configure(text="No movies match your search.")
        except Exception as e:
            self.title_label.configure(text="Error Searching")
            self.description_label.configure(text=f"Error: {str(e)}")
    
    def previous_movie(self):
        """Navigate to previous movie"""
        if self.current_movie_index > 0:
            self.current_movie_index -= 1
            self.update_movie_display()
    
    def next_movie(self):
        """Navigate to next movie"""
        if self.current_movie_index < len(self.movies) - 1:
            self.current_movie_index += 1
            self.update_movie_display()

if __name__ == "__main__":
    app = MovieApp()
    app.mainloop()