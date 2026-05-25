package dev.sim0n.iridium.math.statistic.function.impl;

import dev.sim0n.iridium.math.statistic.function.AbstractStatisticFunction;
import dev.sim0n.iridium.math.statistic.function.StatisticFunction;
import dev.sim0n.iridium.math.statistic.function.impl.Variance;

public class StandardDeviation
extends AbstractStatisticFunction {
    private StatisticFunction m2 = new Variance();

    public double evaluate(double[] dArray) {
        return this.sqrt(this.m2.evaluate(dArray));
    }
}
