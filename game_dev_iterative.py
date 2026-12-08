import time

# Represents a game mechanic that can be iterated upon.
class GameMechanic:
    def __init__(self, name):
        self.name = name
        self.description = "Initial concept"
        self.implementation = "Not started"
        self.feedback = []
        self.is_ready = False

    def update_spec(self, new_description):
        # Spec-first approach would lock this down early.
        # Here, we allow it to evolve.
        self.description = new_description
        print(f"\n--- Spec Updated for '{self.name}' ---")
        print(f"New Description: {self.description}")

    def implement(self, code_snippet):
        # In a real game, this would be actual code.
        # Here, we simulate implementation and testing.
        self.implementation = code_snippet
        print(f"\n--- Implementing '{self.name}' ---")
        print(f"Code: {self.implementation}")
        time.sleep(0.5) # Simulate development time
        print("Implementation complete. Basic testing passed.")

    def gather_feedback(self, feedback_item):
        self.feedback.append(feedback_item)
        print(f"Feedback received for '{self.name}': {feedback_item}")

    def refine(self):
        # Iterative refinement based on feedback.
        if not self.feedback:
            print(f"\nNo feedback yet for '{self.name}'. Moving to next stage.")
            return

        print(f"\n--- Refining '{self.name}' based on feedback ---")
        # Simulate refining the spec and implementation based on feedback.
        if "clunky controls" in self.feedback[-1].lower():
            self.update_spec(f"{self.description} - Controls made more responsive.")
            self.implement(f"{self.implementation} + improved_controls()")
        elif "too slow" in self.feedback[-1].lower():
            self.update_spec(f"{self.description} - Speed adjusted.")
            self.implement(f"{self.implementation} + adjusted_speed()")
        else:
            self.update_spec(f"{self.description} - Minor tweaks.")
            self.implement(f"{self.implementation} + minor_tweaks()")

        self.feedback = [] # Clear feedback after refinement

    def finalize(self):
        self.is_ready = True
        print(f"\n'{self.name}' is now finalized and ready!")

# --- Demonstrating iterative development vs. strict spec-first ---

print("--- Spec-First (Simulated - would be slow and rigid) ---")
# In a strict spec-first, we'd spend days/weeks defining this.
# The code would be written only after the spec is finalized.
# This simulation skips that lengthy, potentially wasteful, upfront phase.

print("\n--- Iterative Development (Build & Write) ---")

# 1. Initial Concept and Quick Implementation
movement_mechanic = GameMechanic("Player Movement")
movement_mechanic.update_spec("Basic WASD movement.")
movement_mechanic.implement("move(direction)")

# 2. Early Feedback and Refinement
movement_mechanic.gather_feedback("Movement feels a bit clunky.")
movement_mechanic.refine()

# 3. Further Iteration
movement_mechanic.gather_feedback("It's still a little too slow for combat.")
movement_mechanic.refine()

# 4. Finalization
movement_mechanic.finalize()

# Another mechanic to show multiple parallel iterations
jump_mechanic = GameMechanic("Jumping")
jump_mechanic.update_spec("Simple jump with fixed height.")
jump_mechanic.implement("jump(height)")
jump_mechanic.gather_feedback("Jump height is okay, but feels floaty.")
jump_mechanic.refine()
jump_mechanic.finalize()

print("\n--- Iterative development allows for flexibility and faster prototyping. ---")
