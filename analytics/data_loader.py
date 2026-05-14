import csv


class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        try:
            with open(self.filename, "r", encoding="utf-8") as file:
                reader = csv.DictReader(file)

                for row in reader:
                    self.students.append(row)

            print("CSV loaded successfully.")

        except Exception as e:
            print("Error loading CSV:", e)

    def preview(self, rows=5):
        print("\nPreview data:")

        for student in self.students[:rows]:
            print(student)