# Simple Recommendation System

A beginner-friendly Python project that recommends items based on user preferences.

## Project Goal

Create a simple recommendation system based on user choices or interests.

## Key Requirements

- Take user input such as choices or interests
- Match preferences using logic or pattern matching
- Display recommended items
- Run in a simple console-based program

## Key Skills Used

- Python basics
- Control flow
- If-else logic
- Dictionary data structure
- Functions
- User input handling
- Basic recommendation concepts

## How It Works

The system asks the user to select a category such as:

- Movies
- Music
- Books
- Games

Then it asks for the user's interest, for example:

- Action
- Comedy
- Horror
- Romance
- Sad
- Party
- Relaxing
- Racing
- Puzzle

After matching the category and interest, the program displays recommended items.

## Project Structure

```text
simple-recommendation-system/
│
├── main.py
├── requirements.txt
├── sample_output.txt
└── README.md
```

## How to Run

1. Download or clone this project.
2. Open the project folder in VS Code or any code editor.
3. Run this command:

```bash
python main.py
```

## Sample Input

```text
Enter a category: movies
Enter your interest: action
```

## Sample Output

```text
Recommended Items for You:
1. John Wick
2. Mad Max: Fury Road
3. Mission Impossible
```

## GitHub Push Commands

```bash
git init
git add .
git commit -m "Add simple recommendation system project"
git branch -M main
git remote add origin https://github.com/your-username/simple-recommendation-system.git
git push -u origin main
```

## Future Improvements

- Add rating-based recommendations
- Add more categories
- Add similarity score
- Create a web interface
- Store user preferences in a database
