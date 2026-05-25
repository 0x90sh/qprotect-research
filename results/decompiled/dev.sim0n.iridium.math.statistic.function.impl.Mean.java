package dev.sim0n.iridium.math.statistic.function.impl;

import dev.sim0n.iridium.math.statistic.function.AbstractStatisticFunction;
import dev.sim0n.iridium.math.statistic.function.impl.Sum;

public class Mean
extends AbstractStatisticFunction {
    public double evaluate(double[] dArray) {
        int n = dArray.length;
        double d = new Sum().evaluate(dArray);
        return d /= (double)n;
    }
}
