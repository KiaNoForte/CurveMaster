import sys
import os
from PyQt6.QtWidgets import QApplication, QFileDialog
from PyQt6.QtCore import QCoreApplication
from gui_layout import MainWindow # The View
from student_data import GradeBook # The Model

# Define the default filename for saving/loading data
DEFAULT_FILENAME = "grades.csv"

class GradeController:
    
    #The Controller handles the application logic, connecting the GUI (View) 
    #to the data management (Model).
    #It enforces data validation and handles runtime exceptions.
    
    def __init__(self, view: MainWindow, model: GradeBook) -> None:
        """
        Initializes the Controller and connects all UI signals to logic methods.
        
        Args:
            view (MainWindow): The PyQt6 main window instance.
            model (GradeBook): The GradeBook data model instance.
        """
        self.view = view
        self.model = model
        
        # Connect Signals to Slots (methods)
        self.connect_signals()
        
        # Initialize the UI display
        self.update_view()

    def connect_signals(self) -> None:
        #Establishes connections between GUI events and controller methods.
        
        # Input & Calculation
        self.view.add_button.clicked.connect(self.handle_add_score)
        self.view.score_input.returnPressed.connect(self.handle_add_score) # Allows using Enter key
        
        # File I/O
        self.view.save_button.clicked.connect(self.handle_save_data)
        self.view.load_button.clicked.connect(self.handle_load_data)
        
        # Exit
        self.view.exit_button.clicked.connect(QCoreApplication.instance().quit)

    def update_view(self) -> None:
        
        #Refreshes the GUI table and statistics based on the current model state.
        #This must be called any time the model data changes (add, load).
        
        # 1. Get processed data from the model
        data = self.model.get_all_data()
        
        # 2. Update the table display
        self.view.update_table(data)
        
        # 3. Update the statistics labels
        best_score = self.model.get_best_score()
        average = self.model.get_average_score()
        self.view.update_stats(best_score, average)

    def validate_score(self, score_str: str) -> Optional[int]:
        """
        Validates input string for type and range checks[cite: 11, 16].
        
        Args:
            score_str (str): The raw text input from the QLineEdit.
            
        Returns:
            Optional[int]: The validated integer score, or None if invalid.
        """
        # --- EXCEPTION HANDLING & DATA VALIDATION ---
        try:
            score = int(score_str)
        except ValueError:
            # Handles non-integer input (e.g., words, floating point values) 
            self.view.show_error("Invalid Input: Please enter a whole number for the score.")
            return None

        # Check score range (0 to 100) 
        if not 0 <= score <= 100:
            self.view.show_error("Invalid Score: Score must be between 0 and 100.")
            return None
            
        return score

    def handle_add_score(self) -> None:
        """
        Handles the event when the user tries to add a new score.
        """
        score_input = self.view.score_input.text()
        validated_score = self.validate_score(score_input)
        
        if validated_score is not None:
            # Add validated score to the model
            self.model.add_student(validated_score)
            
            # Refresh the entire display
            self.update_view()
            
            # Clear the input field for the next entry
            self.view.score_input.clear()
            self.view.score_input.setFocus() # Keep focus on input

    def handle_save_data(self) -> None:
        """
        Handles saving the current gradebook to a CSV file.
        Uses QFileDialog for user-friendly file selection.
        """
        # Use QFileDialog to get a file path from the user
        filename, _ = QFileDialog.getSaveFileName(
            self.view, 
            "Save Gradebook", 
            DEFAULT_FILENAME, 
            "CSV Files (*.csv)"
        )

        if filename:
            # --- EXCEPTION HANDLING (File I/O) ---
            try:
                self.model.save_to_csv(filename)
                self.view.show_info(f"Successfully saved data to:\n{os.path.basename(filename)}")
            except IOError:
                self.view.show_error("Error: Could not write to file. Check permissions.")
                
    def handle_load_data(self) -> None:
        
        #Handles loading student scores from a CSV file.
        #Uses QFileDialog for user-friendly file selection.
        
        filename, _ = QFileDialog.getOpenFileName(
            self.view, 
            "Load Gradebook", 
            "", # Start directory empty
            "CSV Files (*.csv)"
        )
        
        if filename:
            # --- EXCEPTION HANDLING (File I/O and Data Corruption) ---
            try:
                self.model.load_from_csv(filename)
                # Refresh the display with the newly loaded data
                self.update_view()
                self.view.show_info(f"Successfully loaded data from:\n{os.path.basename(filename)}")
            except FileNotFoundError:
                self.view.show_error("Error: The specified file was not found.")
            except ValueError:
                self.view.show_error("Error: File data is corrupt or contains non-numeric entries.")


if __name__ == '__main__':
    # 1. Boilerplate Application Setup
    app = QApplication(sys.argv)
    
    # 2. Instantiate Model and View
    grade_model = GradeBook()
    main_window = MainWindow()
    
    # 3. Instantiate Controller (The connection layer)
    controller = GradeController(main_window, grade_model)
    
    # 4. Show the UI and run the application
    main_window.show()
    sys.exit(app.exec())
