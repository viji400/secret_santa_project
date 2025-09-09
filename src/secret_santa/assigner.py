import random
from typing import List, Dict, Optional
from .models import Employee

class AssignmentEngine:
    def __init__(self, employees: List[Employee], previous: Optional[Dict[str, str]] = None, seed: Optional[int] = None):
        if seed is not None:
            random.seed(seed)
        self.employees = employees
        self.previous = previous or {}
        self.email_to_employee = {e.email: e for e in employees}
        if len(self.email_to_employee) != len(employees):
            raise ValueError("Duplicate employee emails found")
        self._all_emails = set(self.email_to_employee.keys())

    def _build_candidate_sets(self) -> Dict[str, set]:
        candidates = {}
        for e in self.employees:
            excluded = {e.email}
            prev_child = self.previous.get(e.email)
            if prev_child:
                excluded.add(prev_child)
            candidates[e.email] = set(self._all_emails - excluded)
        return candidates

    def find_assignment(self) -> Dict[str, str]:
        """
        Returns mapping: giver_email -> recipient_email
        Raises ValueError if impossible.
        """
        candidates = self._build_candidate_sets()
        n = len(self.employees)

        def backtrack(assignments: Dict[str, str]) -> Optional[Dict[str, str]]:
            if len(assignments) == n:
                return dict(assignments)
            used = set(assignments.values())
            unassigned = [g for g in candidates.keys() if g not in assignments]
            option_pairs = []
            for g in unassigned:
                opts = [r for r in candidates[g] if r not in used]
                if not opts:
                    return None
                option_pairs.append((g, opts))
            giver, opts = min(option_pairs, key=lambda t: len(t[1]))
            random.shuffle(opts)
            for recipient in opts:
                assignments[giver] = recipient
                result = backtrack(assignments)
                if result:
                    return result
                del assignments[giver]
            return None

        result = backtrack({})
        if not result:
            raise ValueError("No valid assignment found with current constraints.")
        return result
