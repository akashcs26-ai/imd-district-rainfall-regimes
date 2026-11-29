
import argparse
import sys
from pathlib import Path

from src.ingestion import read_and_validate, cleaned_data
from src.analyzer import ClimateRegimeClassifier
from src.visualizer import RainfallVisualizer


def run_pipeline(input_file, output_dir, report_dir):

    input_file = Path(input_file)
    output_dir = Path(output_dir)
    report_dir = Path(report_dir)

    print("\n========================================")
    print(" IMD DISTRICT RAINFALL ANALYSIS PIPELINE")
    print("========================================")

    # Step 1: Check input
    print("\n[1/4] Checking input dataset...")

    if not input_file.exists():
        raise FileNotFoundError(f"Input dataset not found: {input_file}")
    print("Input file:", input_file)

    # Step 2: Ingestion and cleaning
    print("\n[2/4] Reading and validating rainfall records...")

    records, audit_entries = read_and_validate(input_file)
    clean_file, audit_file = cleaned_data(records,audit_entries,output_dir)

    print("Records retained:", len(records))
    print("Validation findings:", len(audit_entries))
    print("Cleaned CSV:", clean_file)
    print("Audit log:", audit_file)

    # Step 3: Analysis and classification
    print("\n[3/4] Analyzing rainfall metrics...")

    classifier = ClimateRegimeClassifier(data_path=clean_file)

    enriched_df, regime_summary = classifier.run_analysis()

    print("\nRainfall regime summary:")
    print(regime_summary.to_string(index=False))

    # Save analytical district results
    output_dir.mkdir(parents=True, exist_ok=True)

    analysis_file = output_dir / "district_rainfall_analysis.csv"
    enriched_df.to_csv(analysis_file, index=False)

    print("\nDistrict analysis saved:", analysis_file)

    # Step 4: Visualizations
    print("\n[4/4] Generating visualizations...")

    visualizer = RainfallVisualizer(enriched_df,reports_dir=report_dir )

    generated_files = visualizer.generate_all()

    for name, path in generated_files.items():
        print(f"{name}: {path}")

    print("\n========================================")
    print(" PIPELINE COMPLETED SUCCESSFULLY")
    print("========================================")

    return 0


def main():

    parser = argparse.ArgumentParser(description="IMD District Rainfall Analysis Pipeline")
    parser.add_argument("--input",required=True,help="Path to the raw rainfall CSV file")
    parser.add_argument("--output-dir",required=True,help="Directory for cleaned and analyzed CSV files")
    parser.add_argument("--report-dir",required=True,help="Directory for figures and interactive dashboard")
    args = parser.parse_args()

    try:
        return run_pipeline(args.input,args.output_dir,args.report_dir)

    except (FileNotFoundError, PermissionError, ValueError, OSError) as error:
        print(f"\nPIPELINE ERROR: {error}", file=sys.stderr)
        return 1

    except Exception as error:
        print(f"\nUNEXPECTED ERROR: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
