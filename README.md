# findTheDirector
=================

## What this program does
----------------------

`findTheDirector.py` is a small Python script that looks up a movie title using the IMDbPY library and prints the movie's director(s) to the console.

## Why this exists
----------------

It's a quick utility / demo that shows how to use IMDbPY to search for a movie and retrieve director information.

## Requirements
------------

- Python 3.8+ (installed and available on PATH)
- The IMDbPY package (the script was tested with IMDbPY v2023.05.01). Install it with pip.

## Installation
------------

Open PowerShell and run:

```powershell
python -m pip install --user IMDbPY
```

(If you prefer a virtual environment, create one and install into it instead.)

## How to run
----------

From PowerShell, change to the directory containing the script and run:

```powershell
python .\findTheDirector.py
```

The script will prompt you for a movie name. Type a title (for example: "The Godfather") and press Enter. The script will then attempt to look up the movie and print the director(s) or an explanatory message if it can't find director information.

## Troubleshooting
---------------

- If the script prints "No director information found" for a well-known movie, the IMDbPY package may not be requesting the correct information sets by default. The script requests the 'main' and 'credits' info sets to retrieve director information; some IMDbPY versions use different info set names. See the note below.

- If you get an ImportError: ensure `IMDbPY` is installed for the Python interpreter you run (check `python -m pip show IMDbPY`).

- If you see logging errors about "unknown information set 'credits'", your installed IMDbPY may not support that infoset name. Update IMDbPY or inspect available movie info sets with a short snippet:

```powershell
python -c "from imdb import IMDb; ia=IMDb(); print(sorted(ia.get_movie_infoset()))"
```

Look for something like 'main', 'full credits', 'credits' or similar and edit the script's get_movie call accordingly (the script requests `info=['main','credits']`).

## Notes
-----

- The script is intentionally small and uses the first search result returned by IMDbPY. For ambiguous titles you may want to expand it to show multiple search results and let the user pick the correct one.

- This project contains only a single script. Contributions and improvements are welcome.

## License
-------

This is provided as-is for demonstration purposes; no license is attached.

### I love you all! Happy Coding!!