class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        print("Not implemented — use a child class")

    def print_results(self):
        for key, value in self.result.items():
            print(f"{key}: {value}")

    def __str__(self):
        return f"DataAnalyser: base class, {len(self.students)} students"


class GpaAnalyser(DataAnalyser):
    def __init__(self, students):
        super().__init__(students)

    def analyse(self):
        gpas = list(
            map(
                lambda s: float(s["GPA"]),
                filter(lambda s: s["GPA"] != "", self.students)
            )
        )

        high_performers = list(filter(lambda g: g > 3.5, gpas))

        self.result = {
            "total_students": len(gpas),
            "average_gpa": round(sum(gpas) / len(gpas), 2),
            "max_gpa": max(gpas),
            "min_gpa": min(gpas),
            "high_performers": len(high_performers)
        }

    def print_results(self):
        print("\n==============================")
        print("GPA ANALYSIS REPORT")
        print("==============================")

        super().print_results()

        print("==============================")

    def __str__(self):
        return f"GpaAnalyser: GPA Statistics, {len(self.students)} students"


class CountryAnalyser(DataAnalyser):
    def analyse(self):
        countries = list(map(lambda s: s["country"], self.students))

        unique = set(countries)

        counts = {}

        for country in countries:
            counts[country] = counts.get(country, 0) + 1

        top_3 = sorted(counts.items(), key=lambda x: x[1], reverse=True)[:3]

        self.result = {
            "total_students": len(self.students),
            "total_countries": len(unique),
            "top_3": top_3,
            "all_countries": list(unique)
        }

    def print_results(self):
        print("\n==============================")
        print("COUNTRY ANALYSIS REPORT")
        print("==============================")

        super().print_results()

        print("==============================")

    def __str__(self):
        return f"CountryAnalyser: Country Analysis, {len(self.students)} students"