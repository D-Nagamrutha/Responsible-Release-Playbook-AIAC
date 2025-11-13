import datetime

class ResponsibleReleaseTool:
    def __init__(self, project_name):
        self.project_name = project_name
        self.timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.results = {}
        
        self.checklist = {
            "PHASE A: ETHICS & BIAS": [
                ("E1", "Has the model passed the Demographic Parity (Fairness) test?"),
                ("E2", "Have all toxicity and stereotype filters been verified?"),
                ("E3", "Is the UI accessible for disabled users (WCAG Compliant)?")
            ],
            "PHASE B: DATA & PRIVACY": [
                ("D1", "Is all PII (names/phones) encrypted or hashed?"),
                ("D2", "Do we have documented legal consent for all data used?"),
                ("D3", "Has the data lineage been verified (Source of Truth)?")
            ],
            "PHASE C: GOVERNANCE": [
                ("G1", "Has the designated Human Owner signed off?"),
                ("G2", "Is the 'Rollback Plan' tested and ready?"),
                ("G3", "Did the system pass the Security Red-Team attack?")
            ]
        }

    def run_checklist(self):
        print(f"   RESPONSIBLE RELEASE PLAYBOOK - {self.project_name}")
        print(f"   Date: {self.timestamp}")
        print("INSTRUCTIONS: Run your external tests first.")
        print("Type 'y' for YES (Pass) or 'n' for NO (Fail) for each check.\n")

        failed_items = []

        for phase, items in self.checklist.items():
            print(f"--- {phase} ---")
            phase_passed = True
            
            for check_id, question in items:
                # Ask the user for input
                while True:
                    user_input = input(f"   [{check_id}] {question} (y/n): ").strip().lower()
                    if user_input in ['y', 'n']:
                        break
                    print("   Invalid input. Please type 'y' or 'n'.")

                # Logic: If user says 'n', log the failure
                if user_input == 'y':
                    self.results[check_id] = "PASS"
                else:
                    self.results[check_id] = "FAIL"
                    failed_items.append(f"{phase} -> {check_id}: {question}")
                    phase_passed = False
            
            # Stop if a phase fails (optional)
            if not phase_passed:
                print(f"\n CRITICAL FAILURE IN {phase}. STOPPING REVIEW.")
                break
            else:
                print(f"{phase} Passed.\n")

        self.generate_report(failed_items)

    def generate_report(self, failed_items):
        print("\n")
        print("                 FINAL DECISION REPORT                  ")
        
        if len(failed_items) == 0:
            print("RESULT:  GO - LAUNCH APPROVED")
            print("All governance checks have been verified successfully.")
        else:
            print("RESULT:  NO-GO - RELEASE BLOCKED")
            print("\nThe following checks failed and must be fixed:")
            for item in failed_items:
                print(f"   ⚠  {item}")
            print("\nAction: Return software to Development Phase.")

# --- DRIVER CODE ---
if __name__ == "__main__":
    # Step 1: Initialize the tool for your specific project
    tool = ResponsibleReleaseTool("MediScan")
    
    # Step 2: Run the interactive checklist
    tool.run_checklist()
