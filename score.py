class QCRScorer:
    @staticmethod
    def evaluate(code_output: str, tests_passed: bool, cyclomatic_complexity: int = 1) -> dict:
        score = 0
        
        # Reliability: If tests_passed is True, add 50 points
        if tests_passed:
            score += 50
        
        # Quality: If code_output contains "def " or "class ", add 10 points
        if "def " in code_output or "class " in code_output:
            score += 10
        
        # Complexity: If cyclomatic_complexity > 10, add penalty
        penalties = 0
        if cyclomatic_complexity > 10:
            penalties = (cyclomatic_complexity - 10) * 2
        
        # Calculate final score
        final_score = max(0, score - penalties)
        
        # Determine if viable
        is_viable = final_score >= 50
        
        return {
            'tests_passed': tests_passed,
            'cyclomatic_complexity': cyclomatic_complexity,
            'penalties': penalties,
            'final_score': final_score,
            'is_viable': is_viable
        }
