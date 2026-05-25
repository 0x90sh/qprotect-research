package dev.sim0n.iridium.math.statistic.function;

import java.util.Collection;
import java.util.List;

public interface StatisticFunction {
    public double evaluate(double[] var1);

    

    default public double evaluate(Collection<? extends Number> var1_1) {
        

        throw new IllegalStateException("Decompilation failed");
    }

    default public double evaluate(double[] dArray, double d) {
        throw new UnsupportedOperationException("Found no implementation for this method!");
    }

    default public boolean test(double[] dArray, double d) {
        return this.evaluate(dArray) == d;
    }

    

    default public boolean test(List<? extends Number> var1_1, double var2_2) {
        

        throw new IllegalStateException("Decompilation failed");
    }
}
