"""
Notebook & Note Classes - Utility for Interview Notes
-----------------------------------------------------
- Note class: ekta note represent kore
- Notebook class: multiple notes store & manage kore
- Features:
    1. Add note
    2. Show all notes
    3. Search note by tag
    4. Quick revision-friendly
"""

class Note:
    def __init__(self, title, content, tags=[]):
        """
        Initialize a note.
        :param title: Note title (string)
        :param content: Note content (string)
        :param tags: List of tags, e.g., ['OOP', 'Inheritance']
        """
        self.title = title
        self.content = content
        self.tags = tags

    def display(self):
        """
        Print note in readable format
        """
        print(f"Title: {self.title}")
        print("-"*len(f"Title: {self.title}"))
        print(f"Content:\n{self.content}")
        if self.tags:
            print(f"Tags: {', '.join(self.tags)}")
        print("\n")


class Notebook:
    def __init__(self, name):
        """
        Initialize notebook
        :param name: Notebook name (string)
        """
        self.name = name
        self.notes = []

    def add_note(self, note):
        """
        Add a Note object to the notebook
        """
        self.notes.append(note)

    def show_notes(self):
        """
        Display all notes in the notebook
        """
        print(f"Notebook: {self.name}")
        print("="*len(f"Notebook: {self.name}"))
        for note in self.notes:
            note.display()

    def search_by_tag(self, tag):
        """
        Search notes by tag
        :param tag: string
        """
        results = [note for note in self.notes if tag in note.tags]
        if results:
            print(f"Notes with tag '{tag}':\n")
            for note in results:
                note.display()
        else:
            print(f"No notes found with tag '{tag}'.")

# Example usage:from utils.notebook import Note, Notebook

# Create notebook
python_notes = Notebook("Python Interview Notes")

# Add a note
python_notes.add_note(
    Note(
        title="Inheritance",
        content="Child class can inherit properties & methods from Parent class.",
        tags=["OOP", "Inheritance"]
    )
)

# Show all notes
python_notes.show_notes()

# Search notes by tag
python_notes.search_by_tag("OOP")
