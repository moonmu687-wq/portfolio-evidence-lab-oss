/* Four-fund synthetic fixture from src/portfolio_lab/demo.py.
 * Inputs and outputs use percentage points of portfolio NAV.
 * All path calculations below use basis points until the final division.
 */
(function (root) {
  "use strict";
  function calculate(feeder) {
    if (!Number.isInteger(feeder) || feeder < 0 || feeder > 40) {
      throw new RangeError("Fund D must be an integer weight between 0 and 40.");
    }
    const defensive = 40 - feeder;
    const direct = 35 * 45 + 25 * 40;
    const indirect = feeder * 36;  // D holds 80% A, which holds 45% X.
    const stock = direct + indirect;
    // D is 10% unreported, plus the unreported 30% of its 80% allocation to A.
    const unknown = 35 * 30 + 25 * 40 + defensive * 10 + feeder * 34;
    const other = 35 * 25 + 25 * 20 + defensive * 90 + feeder * 30;
    if (stock + other + unknown !== 10000) throw new Error("Unbalanced holdings");
    return {
      direct: direct / 100, indirect: indirect / 100, stock: stock / 100,
      other: other / 100, unknown: unknown / 100, defensive
    };
  }
  if (typeof module === "object" && module.exports) module.exports = { calculate };
  else root.PortfolioExample = { calculate };
})(typeof window === "object" ? window : null);
