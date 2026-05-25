package dev.sim0n.iridium.math.statistic.function.impl;

import dev.sim0n.iridium.math.statistic.function.AbstractStatisticFunction;
import java.lang.invoke.LambdaMetafactory;
import java.util.Arrays;
import java.util.function.IntPredicate;
import java.util.function.IntToDoubleFunction;
import java.util.stream.IntStream;

public class Mode
extends AbstractStatisticFunction {
    public double evaluate(double[] dArray) {
        int n = dArray.length;
        Object object = dArray.clone();
        Class<double[]> clazz = double[].class;
        Arrays.sort(clazz);
        double[] dArray2 = IntStream.range(0, n).mapToDouble((IntToDoubleFunction)LambdaMetafactory.metafactory(null, null, null, (I)D, lambda$evaluate$1(int double[] int ), (I)D)((int)n, clazz)).toArray();
        double d = Arrays.stream(dArray2).max().orElse(Double.NaN);
        return d;
    }

    private static  double lambda$evaluate$1(int n, double[] dArray, int n2) {
        return IntStream.range(0, n).filter((IntPredicate)LambdaMetafactory.metafactory(null, null, null, (I)Z, lambda$evaluate$0(double[] int int ), (I)Z)((double[])dArray, (int)n2)).count();
    }

    private static  boolean lambda$evaluate$0(double[] dArray, int n, int n2) {
        return dArray[n2] == dArray[n];
    }
}
