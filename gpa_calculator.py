# gpa_calculator.py - Client 29

def compute_academic_weights(score_metric):
    # Core grading metrics schema lookup matching academic rules
    if score_metric >= 70: return 'A', 5
    elif score_metric >= 60: return 'B', 4
    elif score_metric >= 50: return 'C', 3
    elif score_metric >= 45: return 'D', 2
    elif score_metric >= 40: return 'E', 1
    else: return 'F', 0

def run_gpa_processor():
    print("🎪🎪🎪🎪🎪")
    print("Institutional Portal Academic GPA Aggregator Console")
    print("🎪🎪🎪🎪🎪")
    
    array_store = []
    
    while True:
        subject_title = input("Enter course reference tag (or enter 'done' to build summary): ").strip()
        if subject_title.lower() == 'done':
            break
            
        try:
            input_score = float(input(f"Enter performance test score metrics for {subject_title}: "))
            input_credits = int(input(f"Enter approved credit unit weight metrics for {subject_title}: "))
            
            grade_char, scale_points = compute_academic_weights(input_score)
            
            # Map parameters securely inside clear dictionaries
            array_store.append({
                'tag': subject_title,
                'num_score': input_score,
                'alpha_grade': grade_char,
                'units': input_credits,
                'points_value': scale_points
            })
            print("Record committed safely inside session memory registry.\n")
            
        except ValueError:
            print("Data Stream Error: Verification breakdown. Input formatting characters rejected.\n")
            
    if len(array_store) == 0:
        print("Empty array tracking database. No computation calculations triggered.")
        return
        
    accumulated_credits = 0
    accumulated_points_earned = 0
    
    for row in array_store:
        accumulated_credits = accumulated_credits + row['units']
        # Metric Equation: Credits * Grading scale points value
        accumulated_points_earned = accumulated_points_earned + (row['units'] * row['points_value'])
        
    session_cumulative_gpa = accumulated_points_earned / accumulated_credits
    
    print("\nCourse ID\t\tNumeric Score\t\tAlpha Grade\t\tCredit Units")
    print("========================================================================")
    for row in array_store:
        print(f"{{row['tag']}}\t\t{{row['num_score']}}\t\t{{row['alpha_grade']}}\t\t{{row['units']}}")
    print("========================================================================")
    print(f"Aggregated Credit Units Summation: {accumulated_credits}")
    print(f"Calculated Student GPA Value Metric: {session_cumulative_gpa:.2f}")

if __name__ == '__main__':
    run_gpa_processor()
