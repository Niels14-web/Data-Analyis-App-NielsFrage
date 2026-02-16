"""
Lab5: Data Analysis App
Author: Niels Frage
This program allows users to load and analyze data from two CSV files:
"PopChange.csv" and "Housing.csv"."""

import pandas as pd
import matplotlib.pyplot as plt

class DataAnalysisApp:
    """Class to handle File I/O, Stats and Visualization"""

    def __init__(self,):
        """Initialize the DataAnalysisApp class."""
        self.df = None

    def load_data(self, filename):
        """Loads a CSV file and handles errors if the file is not found."""
        try:
            self.df = pd.read_csv(filename)
            print(f"Successfully loaded {filename}")
            return True
        except FileNotFoundError:
            print(f"Error: The file {filename} was not found.")
            return False
        except pd.errors.EmptyDataError:
            print(f"Error: The file {filename} is empty.")
            return False
        except pd.errors.ParserError:
            print(f"Error: The file {filename} is not in the correct format.")
            return False

    def run_analysis(self, column_name):
        """Calculates statistics and displays a histogram"""
        print(f"THe statistics for the column {column_name} are:")
        print(f"Count: {self.df[column_name].count()}")
        print(f"Mean: {self.df[column_name].mean():.2f}")
        print(f"Standard Deviation: {self.df[column_name].std():.2f}")
        print(f"Minimum: {self.df[column_name].min()}")
        print(f"Maximum: {self.df[column_name].max()}")

        #Displays Histogram
        plt.hist(self.df[column_name].dropna(), bins=15, color='blue', edgecolor='black')
        plt.title(f'Histogram of {column_name}')
        plt.xlabel("Value")
        plt.ylabel("Frequency")
        plt.grid(True)
        plt.show()


def population_menu(app):
    """Menu for population data analysis."""
    while True:
        print("Select the column you want to analyze:")
        print("a. Pop Apr 1")
        print("b. Pop Jul 1")
        print("c. Change Pop")
        print("d. Back to main menu")
        choice = input("Enter your choice (a, b, c, or d): ").lower()

        if choice == 'a':
            app.run_analysis("Pop Apr 1")
        elif choice == 'b':
            app.run_analysis("Pop Jul 1")
        elif choice == 'c':
            app.run_analysis("Change Pop")
        elif choice == 'd':
            print ("Returning to main menu...")
            break
        else:
            print("Invalid choice. Please try again.")


def housing_menu(app):
    """Menu for housing data analysis."""
    while True:
        print("Select the column you want to analyze:")
        print("a. AGE")
        print("b. BEDRMS")
        print("c. BUILT")
        print("d. ROOMS")
        print("e. UTILITY")
        print("f. Exit to main menu")
        choice = input("Enter your choice (a, b, c, d, e, or f): ").lower()

        if choice == 'a':
            app.run_analysis("AGE")
        elif choice == 'b':
            app.run_analysis("BEDRMS")
        elif choice == 'c':
            app.run_analysis("BUILT")
        elif choice == 'd':
            app.run_analysis("ROOMS")
        elif choice == 'e':
            app.run_analysis("UTILITY")
        elif choice == 'f':
            print("Returning to main menu...")
            break
        else:
            print("Invalid choice. Please try again.")

def main():
    """Main function to run the Data Analysis App."""
    app = DataAnalysisApp()

    while True:
        print("Welcome to the Data Analysis App!")
        print("Select the file you want to analyze:")
        print("1. Population data")
        print("2. Housing data")
        print("3. Exit")

        file_choice = input("Enter your choice (1, 2, or 3): ")
        if file_choice == '1':
            if app.load_data("PopChange.csv"):
                population_menu(app)
        elif file_choice == '2':
            if app.load_data("Housing.csv"):
                housing_menu(app)
        elif file_choice == '3':
            print("Thank you for Using the Data Analysis App. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")
if __name__ == "__main__":
    main()
