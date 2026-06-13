"""
Simple Recommendation System
----------------------------
This project recommends items based on the user's interests.

Key Concepts:
- User input
- If-else / logic building
- Pattern matching
- Basic recommendation concept
"""

# Sample data: categories and recommended items
recommendation_data = {
    "movies": {
        "action": ["John Wick", "Mad Max: Fury Road", "Mission Impossible"],
        "comedy": ["Mr. Bean", "The Mask", "Johnny English"],
        "horror": ["The Conjuring", "Insidious", "A Quiet Place"],
        "romance": ["Titanic", "The Notebook", "La La Land"]
    },
    "music": {
        "sad": ["Arijit Singh Songs", "Atif Aslam Songs", "Lo-fi Sad Playlist"],
        "party": ["Dance Hits", "Punjabi Beats", "EDM Party Mix"],
        "relaxing": ["Lo-fi Beats", "Soft Piano Music", "Acoustic Chill"]
    },
    "books": {
        "motivation": ["Atomic Habits", "The Power of Positive Thinking", "Think and Grow Rich"],
        "technology": ["Python Crash Course", "Clean Code", "Artificial Intelligence Basics"],
        "story": ["Harry Potter", "The Alchemist", "The Hobbit"]
    },
    "games": {
        "action": ["GTA V", "Far Cry 4", "Call of Duty"],
        "racing": ["Need for Speed", "Forza Horizon", "Asphalt 9"],
        "puzzle": ["Candy Crush", "Water Sort Puzzle", "Sudoku"]
    }
}


def show_categories():
    """Display available main categories."""
    print("\nAvailable Categories:")
    for category in recommendation_data:
        print(f"- {category.capitalize()}")


def show_interests(category):
    """Display interests for selected category."""
    print(f"\nAvailable interests in {category.capitalize()}:")
    for interest in recommendation_data[category]:
        print(f"- {interest.capitalize()}")


def recommend_items(category, interest):
    """
    Recommend items based on category and interest.
    This function uses simple matching logic.
    """
    category = category.lower().strip()
    interest = interest.lower().strip()

    if category in recommendation_data:
        if interest in recommendation_data[category]:
            return recommendation_data[category][interest]
        else:
            return []
    else:
        return []


def main():
    print("=" * 45)
    print("      SIMPLE RECOMMENDATION SYSTEM")
    print("=" * 45)

    while True:
        show_categories()

        category = input("\nEnter a category or type 'exit' to quit: ").lower().strip()

        if category == "exit":
            print("\nThank you for using the Recommendation System!")
            break

        if category not in recommendation_data:
            print("\nInvalid category. Please choose from the available categories.")
            continue

        show_interests(category)

        interest = input("\nEnter your interest: ").lower().strip()

        recommendations = recommend_items(category, interest)

        if recommendations:
            print("\nRecommended Items for You:")
            for index, item in enumerate(recommendations, start=1):
                print(f"{index}. {item}")
        else:
            print("\nSorry, no recommendations found for this interest.")

        again = input("\nDo you want another recommendation? (yes/no): ").lower().strip()

        if again != "yes":
            print("\nThank you for using the Recommendation System!")
            break


if __name__ == "__main__":
    main()
