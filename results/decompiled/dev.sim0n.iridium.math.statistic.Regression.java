package dev.sim0n.iridium.math.statistic;

import dev.sim0n.iridium.math.statistic.regression.RegressionResult;
import dev.sim0n.iridium.math.statistic.regression.linear.LinearRegression;
import dev.sim0n.iridium.math.statistic.regression.linear.impl.LeastSquares;

public final class Regression {
    private static LinearRegression LEAST_SQUARES = new LeastSquares();

    public static RegressionResult leastSquares(double[] dArray, double[] dArray2) {
        return LEAST_SQUARES.evaluate(dArray, dArray2);
    }

    private Regression() {
        throw new UnsupportedOperationException("This is a utility class and cannot be instantiated");
    }
}
