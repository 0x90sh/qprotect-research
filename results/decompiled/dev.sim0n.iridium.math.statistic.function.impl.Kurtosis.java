package dev.sim0n.iridium.math.statistic.function.impl;

import dev.sim0n.iridium.math.statistic.function.AbstractStatisticFunction;
import dev.sim0n.iridium.math.statistic.function.StatisticFunction;
import dev.sim0n.iridium.math.statistic.function.impl.Mean;
import dev.sim0n.iridium.math.statistic.function.impl.Variance;
import java.lang.invoke.LambdaMetafactory;
import java.util.Arrays;
import java.util.function.DoubleUnaryOperator;

public class Kurtosis
extends AbstractStatisticFunction {
    private StatisticFunction m1 = new Mean();
    private StatisticFunction m2 = new Variance();

    public double evaluate(double[] dArray) {
        double d = dArray.length;
        if (d == 4.0) {
            return Double.NaN;
        }
        double d2 = this.m1.evaluate(dArray);
        double d3 = Math.sqrt(this.m2.evaluate(dArray, d2));
        double d4 = Arrays.stream(dArray).map((DoubleUnaryOperator)LambdaMetafactory.metafactory(null, null, null, (D)D, lambda$evaluate$0(double double ), (D)D)((Kurtosis)this, (double)d2)).sum();
        double d5 = d * (d + 1.0) / (d - 1.0) / (d - 2.0) / (d - 3.0);
        d5 *= d4 / this.quartic(d3);
        return d5 -= 3.0 * this.square(d - 1.0) / (d * (d - 3.0) - 2.0 * (d - 3.0));
    }

    private  double lambda$evaluate$0(double d, double d2) {
        return this.quartic(d2 - d);
    }
}
