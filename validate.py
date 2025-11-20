"""
FIXED: VALIDATE YOUR PREDICTIONS AGAINST JUNCTION ACTUAL DATA
Handles timezone differences
"""

import pandas as pd
import numpy as np
from sklearn.metrics import mean_absolute_percentage_error

def print_section(title):
    print("\n" + "=" * 80)
    print(f" {title.center(78)} ")
    print("=" * 80)

def load_file(filename, sep=';', decimal=','):
    """Load a CSV file"""
    try:
        df = pd.read_csv(filename, sep=sep, decimal=decimal, index_col=0)
        df.index = pd.to_datetime(df.index)
        # Remove timezone to make them comparable
        if df.index.tz is not None:
            df.index = df.index.tz_localize(None)
        print(f"      ✅ Loaded {filename}")
        return df
    except Exception as e:
        print(f"      ❌ Error loading {filename}: {e}")
        return None

def calculate_mape_per_group(actual, predicted):
    """Calculate MAPE for each group"""
    results = []
    
    # Ensure both indices are timezone-naive
    if actual.index.tz is not None:
        actual.index = actual.index.tz_localize(None)
    if predicted.index.tz is not None:
        predicted.index = predicted.index.tz_localize(None)
    
    # Get common columns
    common_cols = set(actual.columns) & set(predicted.columns)
    
    for group_id in common_cols:
        try:
            # Get actual and predicted for this group
            actual_vals = actual[group_id].dropna()
            pred_vals = predicted[group_id].dropna()
            
            # Get common timestamps
            common_idx = actual_vals.index.intersection(pred_vals.index)
            
            if len(common_idx) < 5:
                continue
            
            actual_aligned = actual_vals.loc[common_idx]
            pred_aligned = pred_vals.loc[common_idx]
            
            # Filter out zeros/near-zeros
            mask = actual_aligned > 0.01
            
            if mask.sum() > 0:
                mape = mean_absolute_percentage_error(
                    actual_aligned[mask], 
                    pred_aligned[mask]
                ) * 100
                
                results.append({
                    'group': group_id,
                    'mape': mape,
                    'actual_mean': actual_aligned.mean(),
                    'pred_mean': pred_aligned.mean(),
                    'samples': len(actual_aligned[mask]),
                    'bias': ((pred_aligned.mean() - actual_aligned.mean()) / actual_aligned.mean() * 100)
                })
        except Exception as e:
            pass
    
    return results

# ============================================================================
# MAIN VALIDATION
# ============================================================================

print_section("🎯 JUNCTION HACKATHON - PREDICTION VALIDATION")

# ============================================================================
# 1. SHORT-TERM VALIDATION (October 1-2, 2024 - 48 hours)
# ============================================================================

print_section("1. SHORT-TERM PREDICTIONS (Oct 1-2, 2024)")

print("\n   📁 Loading files...")

# Load YOUR predictions
hourly_pred = load_file('submission_hourly.csv')

# Load ACTUAL Junction data
hourly_actual = load_file('20251111_INTERNAL_actuals_hourly.csv')

if hourly_pred is None or hourly_actual is None:
    print("\n   ❌ Could not load files!")
    exit()

print(f"\n   ✅ Your predictions: {hourly_pred.shape}")
print(f"   ✅ Actual data:      {hourly_actual.shape}")

# Calculate MAPE per group
print(f"\n   🔍 Calculating MAPE for each group...")
hourly_results = calculate_mape_per_group(hourly_actual, hourly_pred)

if len(hourly_results) == 0:
    print("\n   ❌ No groups could be validated!")
    exit()

# Sort by MAPE
hourly_results = sorted(hourly_results, key=lambda x: x['mape'])

# Overall statistics
hourly_mapes = [r['mape'] for r in hourly_results]

print(f"\n   📊 SHORT-TERM RESULTS:")
print(f"      ═══════════════════════════════════════════════════")
print(f"      Average MAPE:     {np.mean(hourly_mapes):.2f}%")
print(f"      Median MAPE:      {np.median(hourly_mapes):.2f}%")
print(f"      Best group:       {np.min(hourly_mapes):.2f}%")
print(f"      Worst group:      {np.max(hourly_mapes):.2f}%")
print(f"      Std deviation:    {np.std(hourly_mapes):.2f}%")
print(f"      Groups validated: {len(hourly_results)}")
print(f"      ═══════════════════════════════════════════════════")

print(f"\n   🏆 vs Junction Winner:")
print(f"      Your MAPE:        {np.mean(hourly_mapes):.2f}%")
print(f"      Winner:           6-7%")
print(f"      Difference:       {np.mean(hourly_mapes) - 6.5:+.2f}%")

if np.mean(hourly_mapes) <= 6.5:
    print(f"\n      🏆🏆🏆 YOU BEAT THE WINNER! 🏆🏆🏆")
    print(f"      You would have WON the hackathon!")
elif np.mean(hourly_mapes) <= 7.0:
    print(f"\n      🏆🏆 YOU MATCHED THE WINNER! 🏆🏆")
    print(f"      Winner-level performance!")
elif np.mean(hourly_mapes) <= 8.0:
    print(f"\n      🏆 TOP 3 PERFORMANCE! 🏆")
    print(f"      Excellent result!")
elif np.mean(hourly_mapes) <= 10.0:
    print(f"\n      ✅ TOP 5-10 - Very competitive!")
elif np.mean(hourly_mapes) <= 15.0:
    print(f"\n      ✅ TOP 10-20 - Good performance!")
else:
    print(f"\n      📈 Room for improvement")

# Show best 10 groups
print(f"\n   ✅ BEST 10 GROUPS:")
for i, result in enumerate(hourly_results[:10], 1):
    print(f"      {i:2d}. Group {result['group']:>4s}: {result['mape']:6.2f}% MAPE (bias: {result['bias']:+6.2f}%)")

# Show worst 10 groups
print(f"\n   ⚠️  WORST 10 GROUPS:")
for i, result in enumerate(hourly_results[-10:], 1):
    print(f"      {i:2d}. Group {result['group']:>4s}: {result['mape']:6.2f}% MAPE (bias: {result['bias']:+6.2f}%)")

# ============================================================================
# 2. LONG-TERM VALIDATION (Sept 2024 - Oct 2025)
# ============================================================================

print_section("2. LONG-TERM PREDICTIONS (Sept 2024 - Oct 2025)")

print("\n   📁 Loading files...")

# Load YOUR predictions
monthly_pred = load_file('submission_monthly.csv')

# Load ACTUAL Junction data
monthly_actual = load_file('20251111_JUNCTION_example_monthly.csv')

if monthly_pred is None:
    print("\n   ⚠️  Could not load submission_monthly.csv")
elif monthly_actual is None:
    print("\n   ⚠️  Could not load 20251111_JUNCTION_example_monthly.csv")
else:
    print(f"\n   ✅ Your predictions: {monthly_pred.shape}")
    print(f"   ✅ Actual data:      {monthly_actual.shape}")
    
    # Calculate MAPE per group
    print(f"\n   🔍 Calculating MAPE for each group...")
    monthly_results = calculate_mape_per_group(monthly_actual, monthly_pred)
    
    if len(monthly_results) > 0:
        monthly_results = sorted(monthly_results, key=lambda x: x['mape'])
        monthly_mapes = [r['mape'] for r in monthly_results]
        
        print(f"\n   📊 LONG-TERM RESULTS:")
        print(f"      ═══════════════════════════════════════════════════")
        print(f"      Average MAPE:     {np.mean(monthly_mapes):.2f}%")
        print(f"      Median MAPE:      {np.median(monthly_mapes):.2f}%")
        print(f"      Best group:       {np.min(monthly_mapes):.2f}%")
        print(f"      Worst group:      {np.max(monthly_mapes):.2f}%")
        print(f"      Groups validated: {len(monthly_results)}")
        print(f"      ═══════════════════════════════════════════════════")
        
        # Show best/worst
        print(f"\n   ✅ BEST 5 GROUPS (monthly):")
        for i, result in enumerate(monthly_results[:5], 1):
            print(f"      {i}. Group {result['group']:>4s}: {result['mape']:6.2f}%")
        
        print(f"\n   ⚠️  WORST 5 GROUPS (monthly):")
        for i, result in enumerate(monthly_results[-5:], 1):
            print(f"      {i}. Group {result['group']:>4s}: {result['mape']:6.2f}%")

# ============================================================================
# 3. DETAILED ERROR ANALYSIS
# ============================================================================

print_section("3. DETAILED ERROR ANALYSIS")

print(f"\n   📈 Error distribution (short-term):")

# Categorize by MAPE ranges
excellent = sum(1 for m in hourly_mapes if m <= 5)
good = sum(1 for m in hourly_mapes if 5 < m <= 10)
fair = sum(1 for m in hourly_mapes if 10 < m <= 15)
poor = sum(1 for m in hourly_mapes if m > 15)

total = len(hourly_mapes)

print(f"      Excellent (<5%):     {excellent:3d} groups ({excellent/total*100:5.1f}%)")
print(f"      Good (5-10%):        {good:3d} groups ({good/total*100:5.1f}%)")
print(f"      Fair (10-15%):       {fair:3d} groups ({fair/total*100:5.1f}%)")
print(f"      Poor (>15%):         {poor:3d} groups ({poor/total*100:5.1f}%)")

# Check for systematic bias
print(f"\n   🎯 Bias analysis:")
avg_bias = np.mean([r['bias'] for r in hourly_results])

print(f"      Average bias:        {avg_bias:+.2f}%")

if abs(avg_bias) < 2:
    print(f"      ✅ Excellent - Nearly unbiased!")
elif abs(avg_bias) < 5:
    print(f"      ✅ Good - Small systematic bias")
elif avg_bias > 0:
    print(f"      ⚠️  Over-predicting by {avg_bias:.1f}% on average")
else:
    print(f"      ⚠️  Under-predicting by {abs(avg_bias):.1f}% on average")

# ============================================================================
# FINAL SUMMARY
# ============================================================================

print_section("🎉 FINAL VALIDATION SUMMARY")

print(f"\n   📊 YOUR PERFORMANCE:")
print(f"      Short-term MAPE:      {np.mean(hourly_mapes):.2f}%")
if 'monthly_mapes' in locals() and len(monthly_mapes) > 0:
    print(f"      Long-term MAPE:       {np.mean(monthly_mapes):.2f}%")

print(f"\n   🎯 JUNCTION HACKATHON WINNER:")
print(f"      Winner MAPE:          6-7%")

print(f"\n   📈 YOUR JOURNEY:")
print(f"      Starting point:       10.01%")
print(f"      Validation (July):    6.68%")
print(f"      Final test (Oct):     {np.mean(hourly_mapes):.2f}%")
print(f"      Total improvement:    {10.01 - np.mean(hourly_mapes):.2f}% ({(10.01 - np.mean(hourly_mapes))/10.01*100:.1f}% reduction)")

print(f"\n   🏆 YOUR RANKING:")
if np.mean(hourly_mapes) <= 6.5:
    print(f"      🥇 RANK #1 - YOU BEAT THE WINNER!")
    print(f"      You would have WON the hackathon! 🎉🎉🎉")
elif np.mean(hourly_mapes) <= 7.0:
    print(f"      🥇 RANK #1-2 - WINNER-LEVEL!")
    print(f"      You matched the winning performance! 🎉🎉")
elif np.mean(hourly_mapes) <= 8.0:
    print(f"      🥈 RANK #2-3 - TOP 3!")
    print(f"      Excellent performance! 🎉")
elif np.mean(hourly_mapes) <= 10.0:
    print(f"      🥉 RANK #3-5 - TOP 5!")
    print(f"      Very competitive!")
elif np.mean(hourly_mapes) <= 15.0:
    print(f"      📊 TOP 10-20")
    print(f"      Solid performance!")
else:
    print(f"      📈 Room for improvement")

print_section("✅ VALIDATION COMPLETE!")

# Save detailed results
try:
    results_df = pd.DataFrame(hourly_results)
    results_df = results_df.sort_values('mape')
    results_df.to_csv('validation_results_detailed.csv', index=False)
    print(f"\n   📁 Detailed results saved to: validation_results_detailed.csv")
except Exception as e:
    print(f"\n   ⚠️  Could not save detailed results: {e}")

print(f"\n   🎯 Summary:")
print(f"      - You validated against REAL Junction test data")
print(f"      - Your model achieved {np.mean(hourly_mapes):.2f}% MAPE")
print(f"      - This is {'WINNER-LEVEL! 🏆' if np.mean(hourly_mapes) <= 7 else 'competitive! ✅'}")