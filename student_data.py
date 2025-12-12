import csv
from typing import List, Dict, Optional

class Student:
    
    #Represents a single student's data.
    #Uses data hiding for the score attribute.
    
    def __init__(self, score: int) -> None:
        """
        Initialize a student with a score.
        
        Args:
            score (int): The student's score (0-100).
        """
        self.__score = score

    @property
    def score(self) -> int:
        """Returns the student's score."""
        return self.__score

    def __str__(self) -> str:
        return f"Score: {self.__score}"


class GradeBook:
    """
    Manages a collection of Student objects and handles 
    grading logic based on the class best score.
    """
    def __init__(self) -> None:
        self.__students: List[Student] = []

    def add_student(self, score: int) -> None:
        """
        Creates a Student object and adds it to the list.
        
        Args:
            score (int): Score to be added.
        """
        new_student = Student(score)
        self.__students.append(new_student)

    def get_best_score(self) -> int:
        """
        Finds the highest score in the current list of students.
        Returns 0 if the list is empty.
        
        Returns:
            int: The highest score.
        """
        if not self.__students:
            return 0
        
        # Extract all scores and find the max
        scores = [s.score for s in self.__students]
        return max(scores)

    def get_average_score(self) -> float:
        """
        Calculates the class average.
        
        Returns:
            float: The average score, or 0.0 if empty.
        """
        if not self.__students:
            return 0.0
            
        total = sum(s.score for s in self.__students)
        return total / len(self.__students)

    def calculate_grade(self, score: int, best_score: int) -> str:
        """
        Determines the letter grade based on the Lab 02 scheme relative to the best score.
        
        Scheme :
        A: score >= best - 10
        B: score >= best - 20
        C: score >= best - 30
        D: score >= best - 40
        F: otherwise
        
        Args:
            score (int): The student's score.
            best_score (int): The highest score in the class.
            
        Returns:
            str: The calculated letter grade.
        """
        if score >= best_score - 10:
            return 'A'
        elif score >= best_score - 20:
            return 'B'
        elif score >= best_score - 30:
            return 'C'
        elif score >= best_score - 40:
            return 'D'
        else:
            return 'F'

    def get_all_data(self) -> List[Dict[str, str]]:
        """
        Retrieves a processed list of all students with their current grades.
        Important: This recalculates grades dynamically based on the current best score.
        
        Returns:
            List[Dict]: A list of dictionaries, e.g., {'score': '70', 'grade': 'A'}
        """
        best = self.get_best_score()
        data_summary = []

        for student in self.__students:
            grade = self.calculate_grade(student.score, best)
            data_summary.append({
                "score": str(student.score),
                "grade": grade
            })
            
        return data_summary

    def save_to_csv(self, filename: str) -> None:
        """
        Saves the current student scores to a CSV file.
        
        Args:
            filename (str): The name of the file to save to.
        
        Raises:
            IOError: If the file cannot be written.
        """
        try:
            with open(filename, mode='w', newline='') as file:
                writer = csv.writer(file)
                # We only need to save raw scores; grades are calculated dynamically
                writer.writerow(["Score"]) 
                for student in self.__students:
                    writer.writerow([student.score])
        except IOError as e:
            # Re-raise the exception to be handled by the GUI/Controller
            raise e

    def load_from_csv(self, filename: str) -> None:
        """
        Loads scores from a CSV file and repopulates the student list.
        
        Args:
            filename (str): The name of the file to read.
            
        Raises:
            FileNotFoundError: If file doesn't exist.
            ValueError: If data in file is corrupt/non-integer.
        """
        try:
            self.__students.clear() # Clear existing data before loading
            with open(filename, mode='r') as file:
                reader = csv.reader(file)
                next(reader, None) # Skip header row
                
                for row in reader:
                    if row: # Check if row is not empty
                        score_str = row[0]
                        self.add_student(int(score_str))
        except FileNotFoundError:
            raise FileNotFoundError("The selected file was not found.")
        except ValueError:
            raise ValueError("File contains invalid data (non-integers).")
