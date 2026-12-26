from src.parser import parse_logs
from src.normalizer import normalize_logs
from src.alerts import generate_alerts
from src.storage import save_alerts


def main():
    input_file = "data/sample_logs.csv"

    try:
        print("Security Log Analyzer Started...")

        logs = parse_logs(input_file)
        print(f"Total logs read: {len(logs)}")

        normalized_logs = normalize_logs(logs)
        print("Logs normalized successfully.")

        alerts = generate_alerts(normalized_logs)
        print(f"Total alerts generated: {len(alerts)}")

        output_file = save_alerts(alerts)
        print(f"Alerts saved to: {output_file}")

    except Exception as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    main()