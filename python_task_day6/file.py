
import csv
import os

INPUT_FILE = "students.csv"
OUTPUT_FILE = "filtered_students.csv"


def process_csv():

    try:
      
        if not os.path.exists(INPUT_FILE):
            raise FileNotFoundError("Input CSV file not found")

        filtered_students = []

      
        with open(INPUT_FILE, "r", newline="") as file:

            reader = csv.DictReader(file)

            
            required_columns = ["register_number", "name", "age", "marks"]
            if reader.fieldnames is None:
               raise ValueError("CSV file has no headers")

            for column in required_columns:
               if column not in reader.fieldnames:
                  raise ValueError(f"Missing column: {column}")
           
                

            for row in reader:

               
                marks = float(row["marks"])

            
                if marks >= 80:
                    filtered_students.append({
                        "register_number": row["register_number"],
                        "name": row["name"],
                        "age": row["age"],
                        "marks": marks
                    })

        
        with open(OUTPUT_FILE, "w", newline="") as file:

            fieldnames = ["register_number", "name", "age", "marks"]

            writer = csv.DictWriter(file, fieldnames=fieldnames)

            writer.writeheader()

            writer.writerows(filtered_students)

        print("CSV processing completed successfully!")
        print("Filtered records saved to:", OUTPUT_FILE)
        print("Number of students selected:", len(filtered_students))

    except FileNotFoundError as e:
        print("File error:", e)

    except PermissionError as e:
        print("Permission error:", e)

    except ValueError as e:
        print("Data error:", e)

    except csv.Error as e:
        print("CSV processing error:", e)

    except OSError as e:
        print("File operation error:", e)


if __name__ == "__main__":
    process_csv()
