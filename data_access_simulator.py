import datetime
"""
DATA-ACCESS POLICY SIMULATOR
Course: CYS 592 - Advanced Computer Security
Name: Tyler Maheu
Concept Overview:
This application demonstrates access control, least privilege enforcement,
and security auditing under two distinct cryptographic access paradigms:
1. Owner-Only Policy (Strict Least Privilege / User-Centric Control)
2. Recovery Access Policy (Exceptional Access / Key Escrow Paradigm)
"""

class Document:
    """
    Represents a fictional sensitive document within the system containing fabricated data.
    """
    def __init__(self, doc_id: str, title: str, content: str, owner_id: str):
        self.doc_id = doc_id
        self.title = title
        self.content = content
        self.owner_id = owner_id

class AuditLogger:
    """
    Handles Security Auditing by capturing and storing details of every access attempt.
    Concept: Ensures accountability and enables post-incident forensic analysis.
    """
    def __init__(self):
        self.logs = []

    def log_attempt(self, user_role: str, doc_id: str, action: str, policy_name: str, granted: bool, reason: str):
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        entry = {
            "timestamp": timestamp,
            "role": user_role,
            "doc_id": doc_id,
            "action": action,
            "policy": policy_name,
            "result": "GRANTED" if granted else "DENIED",
            "reason": reason
        }
        self.logs.append(entry)

    def display_logs(self):
        print("\n=======================================================")
        print("                 SECURITY AUDIT LOGS                   ")
        print("=======================================================")
        if not self.logs:
            print("No access attempts recorded yet.")
        else:
            for i, log in enumerate(self.logs, 1):
                print(f"[{i}] {log['timestamp']} | Policy: {log['policy']:<15} | Role: {log['role']:<18} | "
                      f"Action: {log['action']:<6} | Doc: {log['doc_id']} | Outcome: {log['result']} ({log['reason']})")
        print("=======================================================\n")

class AccessControlSimulator:
    """
    Core engine implementing matrix-based access control tables and policy evaluation logic.
    """
    ROLES = ["Data Owner", "Recovery Agent", "Unauthorized Person"]

    def __init__(self):
        # Fabricated dataset representing sensitive stored files
        self.documents = {
            "DOC001": Document("DOC001", "Fictional Financial Audit", "CONFIDENTIAL: Q3 Financial Summary...", owner_id="Data Owner"),
            "DOC002": Document("DOC002", "Personal Investigative Records", "PRIVATE: Personal logs and statements...", owner_id="Data Owner")
        }
        self.audit_logger = AuditLogger()

        # Permission Matrix 1: Owner-Only Policy (Strict Least Privilege)
        # Only the legitimate owner holds decryption/access capabilities.
        self.owner_only_permissions = {
            "Data Owner": ["READ", "WRITE", "DELETE"],
            "Recovery Agent": [],  # Third-party recovery is strictly denied
            "Unauthorized Person": []
        }

        # Permission Matrix 2: Recovery Access Policy (Exceptional Access / Escrowed Model)
        # Grants exceptional read access to a recovery agent/investigator.
        self.recovery_access_permissions = {
            "Data Owner": ["READ", "WRITE", "DELETE"],
            "Recovery Agent": ["READ"],  # Recovery agent can read data without owner consent
            "Unauthorized Person": []
        }

    def evaluate_access(self, role: str, doc_id: str, action: str, policy_name: str):
        """
        Evaluates a request against the specified policy permissions matrix.
        """
        if doc_id not in self.documents:
            return False, "Document ID does not exist"

        # Select the active policy permission table
        permissions_table = (
            self.owner_only_permissions
            if policy_name == "Owner-Only"
            else self.recovery_access_permissions
        )

        allowed_actions = permissions_table.get(role, [])
        if action in allowed_actions:
            return True, f"Role '{role}' is authorized for '{action}' under {policy_name} Policy."
        else:
            return False, f"Role '{role}' is denied '{action}' under {policy_name} Policy."

    def attempt_access(self, role: str, doc_id: str, action: str, policy_name: str):
        """
        Executes an access attempt and logs the result in the audit log.
        """
        granted, reason = self.evaluate_access(role, doc_id, action, policy_name)
        self.audit_logger.log_attempt(role, doc_id, action, policy_name, granted, reason)
        return granted, reason

    def compare_policies(self, role: str, doc_id: str, action: str):
        """
        Executes the identical access request under both policies to demonstrate policy trade-offs.
        """
        print(f"\n=======================================================")
        print(f"            POLICY COMPARISON SIMULATION               ")
        print(f" Target Document: {doc_id} | Role: {role} | Action: {action}")
        print(f"=======================================================")

        res_owner, reason_owner = self.attempt_access(role, doc_id, action, "Owner-Only")
        res_rec, reason_rec = self.attempt_access(role, doc_id, action, "Recovery Access")

        print(f"\n Owner-Only Policy Result:       {'[ALLOWED]' if res_owner else '[DENIED]'}")
        print(f"    Detail: {reason_owner}")
        print(f" Recovery Access Policy Result:  {'[ALLOWED]' if res_rec else '[DENIED]'}")
        print(f"    Detail: {reason_rec}")

        print("\n--- Class Concepts & Architectural Analysis ---")
        if role == "Recovery Agent":
            print("Trade-off Analysis:")
            print("- Owner-Only Policy: Protects user privacy and enforces Least Privilege, but prevents third-party recovery.")
            print("- Recovery Access Policy: Enables exceptional access for recovery/investigations, but introduces added complexity")
            print("  and broadens the system threat model by creating concentrated credentials.")
        elif role == "Unauthorized Person":
            print("Both policies successfully enforce access boundaries and reject unauthorized entities.")
        else:
            print("The Data Owner maintains full operational capabilities across both access policies.")
        print("=======================================================\n")

def main_menu():
    """
    Command Line Interface (CLI) for user interaction.
    """
    simulator = AccessControlSimulator()

    while True:
        print("\n==========================================")
        print("   DATA-ACCESS POLICY SIMULATOR (CS 492)  ")
        print("==========================================")
        print("1. Simulate Single Access Request")
        print("2. Run Policy Comparison (Owner-Only vs Recovery Access)")
        print("3. View Security Audit Logs")
        print("4. Exit")
        choice = input("Select an option (1-4): ").strip()

        if choice == "1":
            print("\nSelect Role:")
            print("1. Data Owner")
            print("2. Recovery Agent")
            print("3. Unauthorized Person")
            role_choice = input("Choice: ").strip()
            role_map = {"1": "Data Owner", "2": "Recovery Agent", "3": "Unauthorized Person"}
            role = role_map.get(role_choice, "Unauthorized Person")

            doc_id = input("Enter Document ID (DOC001 or DOC002): ").strip()

            print("Select Access Policy:")
            print("1. Owner-Only Policy")
            print("2. Recovery Access Policy")
            policy_choice = input("Choice: ").strip()
            policy = "Owner-Only" if policy_choice == "1" else "Recovery Access"

            action = input("Enter Action (READ, WRITE, DELETE): ").strip().upper()

            granted, reason = simulator.attempt_access(role, doc_id, action, policy)
            print(f"\nResult: {'[ACCESS GRANTED]' if granted else '[ACCESS DENIED]'}")
            print(f"Details: {reason}")

        elif choice == "2":
            print("\nSelect Role for Side-by-Side Comparison:")
            print("1. Data Owner")
            print("2. Recovery Agent")
            print("3. Unauthorized Person")
            role_choice = input("Choice: ").strip()
            role_map = {"1": "Data Owner", "2": "Recovery Agent", "3": "Unauthorized Person"}
            role = role_map.get(role_choice, "Unauthorized Person")

            doc_id = input("Enter Document ID (e.g., DOC001): ").strip()
            action = input("Enter Action (READ, WRITE, DELETE): ").strip().upper()

            simulator.compare_policies(role, doc_id, action)

        elif choice == "3":
            simulator.audit_logger.display_logs()

        elif choice == "4":
            print("Exiting Data-Access Policy Simulator. Goodbye!")
            break
        else:
            print("Invalid selection. Please choose options 1 through 4.")

if __name__ == "__main__":
    main_menu()
