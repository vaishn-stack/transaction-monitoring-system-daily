from reports.report_generator import generate_all_reports
from reports.visualization import generate_all_charts


def main():
    print("=" * 50)
    print("TRANSACTION MONITORING - REPORT GENERATION")
    print("=" * 50)

    print("\nGenerating Reports...")
    generate_all_reports()

    print("\nGenerating Charts...")
    generate_all_charts()

    print("\n" + "=" * 50)
    print("DAY 7 REPORTING TASK COMPLETED SUCCESSFULLY!")
    print("=" * 50)


if __name__ == "__main__":
    main()