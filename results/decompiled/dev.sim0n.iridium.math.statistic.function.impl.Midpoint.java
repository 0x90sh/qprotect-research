package dev.sim0n.iridium.math.statistic.function.impl;

import dev.sim0n.iridium.math.statistic.function.AbstractStatisticFunction;
import dev.sim0n.iridium.math.statistic.function.impl.Max;
import dev.sim0n.iridium.math.statistic.function.impl.Min;

public class Midpoint
extends AbstractStatisticFunction {
    public double evaluate(double[] dArray) {
        double d = new Max().evaluate(dArray);
        double d2 = new Min().evaluate(dArray);
        return (d + d2) / 2.0;
    }
}
