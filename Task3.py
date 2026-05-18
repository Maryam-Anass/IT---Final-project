import argparse
import json
from datetime import datetime, timedelta


def parse_cli_args():
    parser = argparse.ArgumentParser(
        description="StudySprint: create a reusable study session plan from topic files."
    )
    parser.add_argument(
        "--input",
        help="Path to a JSON file containing topics and estimated minutes.",
        required=True,
    )
    parser.add_argument(
        "--output",
        help="Path to save the generated study plan summary.",
        default="study_plan.json",
    )
    parser.add_argument(
        "--session-length",
        help="Total study session duration in minutes.",
        type=int,
        default=120,
    )
    parser.add_argument(
        "--break-minutes",
        help="Length of a break after each topic in minutes.",
        type=int,
        default=5,
    )
    parser.add_argument(
        "--start-time",
        help="Start time for the session in HH:MM format.",
        default="09:00",
    )
    return parser.parse_args()


def load_topics(file_path):
    with open(file_path, "r", encoding="utf-8") as handle:
        data = json.load(handle)
    if not isinstance(data, list):
        raise ValueError("Input JSON must contain a list of topics.")
    topics = []
    for item in data:
        if "name" not in item or "minutes" not in item:
            raise ValueError("Each topic must include 'name' and 'minutes'.")
        topics.append({"name": item["name"], "minutes": int(item["minutes"])})
    return topics


def build_study_plan(topics, session_length, break_minutes, start_time):
    plan = []
    current_time = datetime.strptime(start_time, "%H:%M")
    remaining = session_length

    for topic in topics:
        if topic["minutes"] > remaining:
            break
        start = current_time.strftime("%H:%M")
        end_time = current_time + timedelta(minutes=topic["minutes"])
        end = end_time.strftime("%H:%M")
        plan.append(
            {
                "topic": topic["name"],
                "duration_minutes": topic["minutes"],
                "start": start,
                "end": end,
                "break_after": break_minutes if remaining - topic["minutes"] >= break_minutes else 0,
            }
        )
        current_time = end_time + timedelta(minutes=break_minutes)
        remaining -= topic["minutes"] + break_minutes
        if remaining <= 0:
            break

    return {
        "generated_at": datetime.now().isoformat(timespec="minutes"),
        "session_length_minutes": session_length,
        "break_minutes": break_minutes,
        "start_time": start_time,
        "topics": plan,
        "total_scheduled": sum(item["duration_minutes"] for item in plan),
    }


def save_plan(plan, output_path):
    with open(output_path, "w", encoding="utf-8") as handle:
        json.dump(plan, handle, indent=2)


def summarize_plan(plan):
    lines = []
    lines.append("StudySprint Plan Summary")
    lines.append(f"Generated: {plan['generated_at']}")
    lines.append(f"Session length: {plan['session_length_minutes']} minutes")
    lines.append(f"Break after each topic: {plan['break_minutes']} minutes")
    lines.append("Scheduled topics:")
    for item in plan["topics"]:
        lines.append(
            f" - {item['topic']} from {item['start']} to {item['end']} "
            f"({item['duration_minutes']} min, break {item['break_after']} min)"
        )
    lines.append(f"Total scheduled minutes: {plan['total_scheduled']}")
    return "\n".join(lines)


def main():
    args = parse_cli_args()
    topics = load_topics(args.input)
    plan = build_study_plan(topics, args.session_length, args.break_minutes, args.start_time)
    save_plan(plan, args.output)
    print(summarize_plan(plan))
    print(f"\nPlan written to {args.output}")


if __name__ == "__main__":
    main()
