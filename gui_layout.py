from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QLabel, QLineEdit, QPushButton, QTableWidget, 
    QTableWidgetItem, QHeaderView, QMessageBox, QFrame
)
from PyQt6.QtCore import Qt
from typing import Optional

class MainWindow(QMainWindow):
    
    #The main graphical interface for the CurveMaster Grading System.
    #This class handles the layout and widget initialization only.
    #Logic is handled by the Controller (main.py).
    
    def __init__(self) -> None:
        #Initialize the main window and UI components.
        super().__init__()
        self.setWindowTitle("CurveMaster Grading System")
        self.setGeometry(100, 100, 500, 600) # x, y, width, height
        
        # Central Widget and Main Layout
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.main_layout = QVBoxLayout()
        self.central_widget.setLayout(self.main_layout)

        # Initialize UI components
        self.__setup_ui()

    def __setup_ui(self) -> None:
        #Helper method to construct the widgets and layouts.
        
        # --- TITLE SECTION ---
        self.title_label = QLabel("Classroom Grade Manager")
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title_label.setStyleSheet("font-size: 18px; font-weight: bold; margin-bottom: 10px;")
        self.main_layout.addWidget(self.title_label)

        # --- INPUT SECTION ---
        input_frame = QFrame()
        input_layout = QHBoxLayout()
        input_frame.setLayout(input_layout)

        self.score_label = QLabel("Enter Score (0-100):")
        self.score_input = QLineEdit()
        self.score_input.setPlaceholderText("e.g. 85")
        self.add_button = QPushButton("Add Score")
        self.add_button.setFixedWidth(100)

        input_layout.addWidget(self.score_label)
        input_layout.addWidget(self.score_input)
        input_layout.addWidget(self.add_button)
        
        self.main_layout.addWidget(input_frame)

        # --- SEPARATOR ---
        line = QFrame()
        line.setFrameShape(QFrame.Shape.HLine)
        line.setFrameShadow(QFrame.Shadow.Sunken)
        self.main_layout.addWidget(line)

        # --- STATISTICS SECTION ---
        stats_layout = QHBoxLayout()
        
        self.best_score_label = QLabel("Best Score: N/A")
        self.best_score_label.setStyleSheet("color: green; font-weight: bold;")
        
        self.average_label = QLabel("Class Average: N/A")
        self.average_label.setStyleSheet("color: blue; font-weight: bold;")

        stats_layout.addWidget(self.best_score_label)
        stats_layout.addWidget(self.average_label)
        
        self.main_layout.addLayout(stats_layout)

        # --- TABLE SECTION ---
        self.grade_table = QTableWidget()
        self.grade_table.setColumnCount(2)
        self.grade_table.setHorizontalHeaderLabels(["Score", "Grade"])
        
        # Stretch columns to fill the space
        header = self.grade_table.horizontalHeader()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        
        self.main_layout.addWidget(self.grade_table)

        # --- FILE IO BUTTONS ---
        file_layout = QHBoxLayout()
        
        self.save_button = QPushButton("Save to CSV")
        self.load_button = QPushButton("Load from CSV")
        self.exit_button = QPushButton("Exit")
        self.exit_button.setStyleSheet("background-color: #ffcccc;") # Light red for exit

        file_layout.addWidget(self.save_button)
        file_layout.addWidget(self.load_button)
        file_layout.addWidget(self.exit_button)
        
        self.main_layout.addLayout(file_layout)

    def update_table(self, data: list[dict[str, str]]) -> None:
        """
        Updates the QTableWidget with the provided list of data.
        
        Args:
            data (list[dict]): A list of dictionaries containing 'score' and 'grade'.
        """
        self.grade_table.setRowCount(0) # Clear existing rows
        
        for row_idx, row_data in enumerate(data):
            self.grade_table.insertRow(row_idx)
            
            # Create items
            score_item = QTableWidgetItem(row_data['score'])
            grade_item = QTableWidgetItem(row_data['grade'])
            
            # Center align text
            score_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            grade_item.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
            
            # Make read-only
            score_item.setFlags(Qt.ItemFlag.ItemIsEnabled)
            grade_item.setFlags(Qt.ItemFlag.ItemIsEnabled)

            self.grade_table.setItem(row_idx, 0, score_item)
            self.grade_table.setItem(row_idx, 1, grade_item)

    def update_stats(self, best: int, average: float) -> None:
        """
        Updates the statistics labels.
        
        Args:
            best (int): The best score in the class.
            average (float): The class average.
        """
        self.best_score_label.setText(f"Best Score: {best}")
        self.average_label.setText(f"Class Average: {average:.2f}")

    def show_error(self, message: str) -> None:
        """
        Displays a standard error message box.
        
        Args:
            message (str): The error text to display.
        """
        error_box = QMessageBox()
        error_box.setIcon(QMessageBox.Icon.Critical)
        error_box.setWindowTitle("Error")
        error_box.setText(message)
        error_box.exec()
        
    def show_info(self, message: str) -> None:
        """
        Displays a standard info message box.
        
        Args:
            message (str): The info text to display.
        """
        info_box = QMessageBox()
        info_box.setIcon(QMessageBox.Icon.Information)
        info_box.setWindowTitle("Success")
        info_box.setText(message)
        info_box.exec()
