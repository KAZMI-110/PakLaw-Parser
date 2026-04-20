import re
import os

class LawParser:
    """
    A class to handle the loading and parsing of Pakistani Legal Statutes.
    """
    def __init__(self, filename):
        # Finds the folder path correctly
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        self.file_path = os.path.join(base_dir, 'data', filename)
        self.content = self._load_document()

    def _load_document(self):
        """Internal method to read the text file."""
        if not os.path.exists(self.file_path):
            return None
        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                return f.read()
        except Exception as e:
            print(f"Error reading file: {e}")
            return None

    def get_section(self, section_number):
        """Extracts a specific section using regex."""
        if not self.content:
            return "Document is empty or not loaded."
        
        # Regex to find 'Section X' and stop at the next section
        pattern = rf"(?:Section\s+)?{section_number}[:\.\s]+(.*?)(?=(?:\n(?:Section\s+)?{int(section_number)+1})|$)"
        match = re.search(pattern, self.content, re.DOTALL | re.IGNORECASE)
        
        return match.group(1).strip() if match else f"Section {section_number} not found."

    def search(self, query):
        """Searches for a keyword in the text."""
        if not self.content:
            return []
        lines = self.content.split('\n')
        return [line.strip() for line in lines if query.lower() in line.lower()]

# --- THIS IS THE LOOP PART ---
if __name__ == "__main__":
    print("--- ⚖️ PAKISTAN LAW PARSER ---")
    doc_name = input("Enter law filename in /data (e.g., sample_law.txt): ")
    parser = LawParser(doc_name)

    if parser.content:
        while True:
            print("\n" + "="*30)
            print("MAIN MENU")
            print("1. Find Specific Section")
            print("2. Search by Keyword")
            print("3. Change Document")
            print("4. Exit")
            print("="*30)
            
            choice = input("Select an option (1-4): ")

            if choice == '1':
                num = input("Enter Section Number: ")
                print(f"\n--- Result for Section {num} ---\n")
                print(parser.get_section(num))
            
            elif choice == '2':
                word = input("Enter Keyword: ")
                matches = parser.search(word)
                print(f"\n--- Found {len(matches)} matches ---")
                for i, m in enumerate(matches[:10], 1):
                    print(f"{i}. {m}")
            
            elif choice == '3':
                doc_name = input("Enter new filename in /data: ")
                parser = LawParser(doc_name)
                if not parser.content:
                    print("⚠️ Could not load document. Check the filename.")
            
            elif choice == '4':
                print("Exiting... Good luck with the project!")
                break
            else:
                print("Invalid choice.")
    else:
        print("⚠️ Failed to load the initial document. Please check the 'data' folder and filename.")