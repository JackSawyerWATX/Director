from imdb import IMDb

def find_director():
    ia = IMDb()
    movie_name = input("Enter movie name: ")
    try:
        movies = ia.search_movie(movie_name)
    except Exception as e:
        print(f"Error searching for movie: {e}")
        return

    if not movies:
        print(f"No movie found with the name '{movie_name}'.")
        return

    movie = movies[0]
    try:
        # request credits so director information is included
        full = ia.get_movie(movie.movieID, info=['main', 'credits'])
    except Exception as e:
        print(f"Error fetching movie details: {e}")
        return

    directors = full.get('directors') or full.get('director')
    title = full.get('title') or movie.get('title') or movie_name
    if directors:
        names = [d.get('name') for d in directors if d and d.get('name')]
        if names:
            print(f"The director(s) of '{title}' are: {', '.join(names)}")
            return

    # Debug output to help understand what's returned by IMDbPY
    try:
        print("\nDEBUG: movie search result id:", movie.movieID)
    except Exception:
        print("\nDEBUG: movie has no movieID")

    try:
        # movie is an IMDbPY Movie object; print available keys
        keys = list(full.keys()) if hasattr(full, 'keys') else []
        print("DEBUG: available keys in full movie object:", keys)
        print("DEBUG: director raw (full.get('director')):", full.get('director'))
        print("DEBUG: directors raw (full.get('directors')):", full.get('directors'))
    except Exception as e:
        print("DEBUG: error while inspecting movie object:", e)

    print(f"No director information found for '{title}'.")


if __name__ == '__main__':
    find_director()
