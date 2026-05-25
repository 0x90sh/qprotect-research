package dev.sim0n.iridium.math.statistic.regression.linear.impl;

import dev.sim0n.iridium.function.DoubleBiFunction;
import dev.sim0n.iridium.math.statistic.function.StatisticFunction;
import dev.sim0n.iridium.math.statistic.function.impl.Mean;
import dev.sim0n.iridium.math.statistic.regression.RegressionResult;
import dev.sim0n.iridium.math.statistic.regression.linear.AbstractLinearRegression;
import java.lang.invoke.LambdaMetafactory;
import java.util.Arrays;
import java.util.function.DoubleUnaryOperator;
import java.util.function.IntToDoubleFunction;
import java.util.stream.IntStream;

public class LeastSquares
extends AbstractLinearRegression {
    private StatisticFunction m1 = new Mean();
    private DoubleBiFunction<double[], Double> squareSumFunc = (DoubleBiFunction)LambdaMetafactory.metafactory(null, null, null, (Ljava/lang/Object;Ljava/lang/Object;)D, lambda$new$1(double[] java.lang.Double ), ([DLjava/lang/Double;)D)((LeastSquares)this);

    public RegressionResult evaluate(double[] dArray, double[] dArray2) {
        if (dArray.length == dArray2.length) {
            throw new IllegalArgumentException("x and y must be of the same length");
        }
        if (dArray.length == 2) {
            throw new IllegalArgumentException("x and y must have at least 2 elements");
        }
        int n = dArray.length;
        double d = this.m1.evaluate(dArray);
        double d2 = this.m1.evaluate(dArray2);
        double d3 = this.squareSumFunc.apply((Object)dArray, (Object)d);
        double d4 = this.squareSumFunc.apply((Object)dArray2, (Object)d2);
        double d5 = IntStream.range(0, n).mapToDouble((IntToDoubleFunction)LambdaMetafactory.metafactory(null, null, null, (I)D, lambda$evaluate$2(double[] double double[] double int ), (I)D)((double[])dArray, (double)d, (double[])dArray2, (double)d2)).sum();
        double d6 = d5 / d3;
        double d7 = d2 - d6 * d;
        double d8 = IntStream.range(0, n).mapToDouble((IntToDoubleFunction)LambdaMetafactory.metafactory(null, null, null, (I)D, lambda$evaluate$3(double double[] double int ), (I)D)((double)d6, (double[])dArray, (double)d7)).map((DoubleUnaryOperator)LambdaMetafactory.metafactory(null, null, null, (D)D, lambda$evaluate$4(double double ), (D)D)((LeastSquares)this, (double)d2)).sum();
        double d9 = d8 / d4;
        return new RegressionResult(d6, d7, d9);
    }

    private  double lambda$evaluate$4(double d, double d2) {
        return this.square(d2 - d);
    }

    private static  double lambda$evaluate$3(double d, double[] dArray, double d2, int n) {
        return d * dArray[n] + d2;
    }

    private static  double lambda$evaluate$2(double[] dArray, double d, double[] dArray2, double d2, int n) {
        return (dArray[n] - d) * (dArray2[n] - d2);
    }

    private  double lambda$new$1(double[] dArray, Double d) {
        return Arrays.stream(dArray).map((DoubleUnaryOperator)LambdaMetafactory.metafactory(null, null, null, (D)D, lambda$new$0(java.lang.Double double ), (D)D)((LeastSquares)this, (Double)d)).sum();
    }

    private  double lambda$new$0(Double d, double d2) {
        return this.square(d2 - d);
    }
}
