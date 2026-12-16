TICKER_A = "V"
TICKER_B = "MA"

# --- Date ranges ---
START_DATE = "2015-01-01"
END_DATE = "2026-07-01"

IN_SAMPLE_END = "2021-12-31"
OUT_OF_SAMPLE_START = "2022-01-01"

VALIDATION_END = "2023-12-31"   # tune hyperparameters using only this window
TEST_START = "2024-01-01"       # final, single evaluation - never used for tuning decisions

ROLLING_WINDOW = 20 ## Default for the standalone compute_z_score only
                    # Strategy derives its own window in fit()
ENTRY_Z = 2.0
EXIT_Z = 0.5
STOP_LOSS_Z = 3.5

TRANSACTION_COST_BPS = 5
SLIPPAGE_BPS = 3
BORROW_RATE_ANNUAL = 0.03

# Window sizing, derived from the pairs' measured half-life
# A window shorter than the half-life makes the rolling mean chase the spread, 
# so z reverts by re-centering rather than by the spread returning. 
# At 3X the half -life the far end of the window has autocorrelation ~0.125 with today

HALFLIFE_WINDOW_MULT = 3.0
MIN_ROLLING_WINDOW = 30
MAX_ROLLING_WINDOW = 250

# Force flat after these many days in a position. 
# Under OU ~75% of the reversion is done by two half-lives. 
# This is th eonly exit that binds under a varince expansion
# The z-stop cannot fire when the rolling std grows with the spread



HALFLIFE_MAX_HOLD_MULT = 2.0
MAX_HOLD_DAYS_CAP = 120




