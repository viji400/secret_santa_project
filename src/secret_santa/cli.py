import argparse
import sys
from .io import read_employees, read_previous_assignments, write_assignments
from .assigner import AssignmentEngine

def main():
    parser = argparse.ArgumentParser(description="Secret Santa assignment tool")
    parser.add_argument('-i', '--input', required=True, help='input employees CSV')
    parser.add_argument('-p', '--previous', default=None, help='previous assignments CSV (optional)')
    parser.add_argument('-o', '--output', required=True, help='output assignments CSV')
    parser.add_argument('--seed', type=int, default=None, help='random seed (optional)')
    args = parser.parse_args()

    try:
        employees = read_employees(args.input)
        previous = read_previous_assignments(args.previous) if args.previous else {}
        engine = AssignmentEngine(employees, previous, seed=args.seed)
        assignments = engine.find_assignment()
        write_assignments(args.output, assignments, engine.email_to_employee)
        print(f"Assignments written to {args.output}")
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == "__main__":
    main()