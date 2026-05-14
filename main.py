from analytics import FileManager
from analytics import DataLoader
from analytics import ResultSaver
from analytics import Report

from analytics.analyser import GpaAnalyser
from analytics.analyser import CountryAnalyser


def main():
    fm = FileManager("students.csv")

    fm.check_file()
    fm.create_output_folder()

    dl = DataLoader("students.csv")

    dl.load()
    dl.preview()

    gpa = GpaAnalyser(dl.students)

    small_data = dl.students[:10]
    country = CountryAnalyser(small_data)

    analysers = [gpa, country]

    print("\n------------------------------")
    print("Running all analysers:")
    print("------------------------------")

    for analyser in analysers:
        print(analyser)

        analyser.analyse()
        analyser.print_results()

    saver = ResultSaver(gpa.result, "output/result.json")

    report = Report(gpa, saver)

    report.generate()


if __name__ == "__main__":
    main()