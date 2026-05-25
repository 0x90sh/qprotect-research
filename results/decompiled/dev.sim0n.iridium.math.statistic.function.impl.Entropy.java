package dev.sim0n.iridium.math.statistic.function.impl;

import dev.sim0n.iridium.math.statistic.function.AbstractStatisticFunction;

public class Entropy
extends AbstractStatisticFunction {
    private static double LN_2 = Math.log(2.0);

    

    public double evaluate(double[] var1) {
        

        throw new IllegalStateException("Decompilation failed");
    }

    private static  double lambda$evaluate$2(double d) {
        return d * (Math.log(d) / LN_2);
    }

    private static  double lambda$evaluate$1(double d, Integer n) {
        return (double)n.intValue() / d;
    }

    private static  Integer lambda$evaluate$0(Double d) {
        return 0;
    }
}
