import json
import os
from pathlib import Path

def view_allure_results():
    results_dir = Path("allure-results")
    
    if not results_dir.exists():
        print("No allure-results directory found!")
        return
    
    result_files = list(results_dir.glob("*-result.json"))
    
    if not result_files:
        print("No result files found!")
        return
    
    print("=" * 80)
    print("ALLURE TEST RESULTS SUMMARY")
    print("=" * 80)
    print()
    
    total_tests = 0
    passed_tests = 0
    failed_tests = 0
    broken_tests = 0
    skipped_tests = 0
    
    for result_file in result_files:
        try:
            with open(result_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                
                total_tests += 1
                test_name = data.get('name', 'Unknown Test')
                status = data.get('status', 'unknown')
                
                if status == 'passed':
                    passed_tests += 1
                    status_icon = '✓'
                elif status == 'failed':
                    failed_tests += 1
                    status_icon = '✗'
                elif status == 'broken':
                    broken_tests += 1
                    status_icon = '⚠'
                elif status == 'skipped':
                    skipped_tests += 1
                    status_icon = '○'
                else:
                    status_icon = '?'
                
                print(f"{status_icon} {test_name}")
                print(f"  Status: {status.upper()}")
                
                # Get labels
                labels = data.get('labels', [])
                for label in labels:
                    if label.get('name') in ['feature', 'story', 'severity']:
                        print(f"  {label['name'].title()}: {label['value']}")
                
                # Get steps
                steps = data.get('steps', [])
                if steps:
                    print(f"  Steps: {len(steps)}")
                    for i, step in enumerate(steps, 1):
                        step_name = step.get('name', 'Unknown step')
                        step_status = step.get('status', 'unknown')
                        print(f"    {i}. {step_name} [{step_status}]")
                
                # Get duration
                start = data.get('start', 0)
                stop = data.get('stop', 0)
                duration_ms = stop - start
                duration_s = duration_ms / 1000
                print(f"  Duration: {duration_s:.2f}s")
                
                # Get error message if failed
                if status in ['failed', 'broken']:
                    status_details = data.get('statusDetails', {})
                    message = status_details.get('message', '')
                    if message:
                        print(f"  Error: {message[:200]}")
                
                print()
                
        except Exception as e:
            print(f"Error reading {result_file.name}: {e}")
            print()
    
    print("=" * 80)
    print("SUMMARY")
    print("=" * 80)
    print(f"Total Tests:  {total_tests}")
    print(f"✓ Passed:     {passed_tests}")
    print(f"✗ Failed:     {failed_tests}")
    print(f"⚠ Broken:     {broken_tests}")
    print(f"○ Skipped:    {skipped_tests}")
    
    if total_tests > 0:
        pass_rate = (passed_tests / total_tests) * 100
        print(f"\nPass Rate: {pass_rate:.1f}%")
    
    print("=" * 80)
    print("\nTo view full interactive report, install Allure CLI:")
    print("  1. Download from: https://github.com/allure-framework/allure2/releases")
    print("  2. Extract and add to PATH")
    print("  3. Run: allure serve allure-results")

if __name__ == "__main__":
    view_allure_results()
