package dev.sim0n.iridium.math.statistic.regression;

public class RegressionResult {
    private double slope;
    private double intercept;
    private double r2;

    public double slope() {
        return this.slope;
    }

    public double intercept() {
        return this.intercept;
    }

    public double determination() {
        return this.r2;
    }

    public RegressionResult(double d, double d2, double d3) {
        this.slope = d;
        this.intercept = d2;
        this.r2 = d3;
    }
}
