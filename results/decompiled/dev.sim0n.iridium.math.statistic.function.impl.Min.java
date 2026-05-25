package dev.sim0n.iridium.math.statistic.function.impl;

import dev.sim0n.iridium.math.statistic.function.AbstractStatisticFunction;
import java.util.Arrays;

public class Min
extends AbstractStatisticFunction {
    public double evaluate(double[] dArray) {
        return Arrays.stream(dArray).min().orElse(Double.NaN);
    }
}
