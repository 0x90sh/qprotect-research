package dev.sim0n.iridium.math.statistic.function.impl;

import dev.sim0n.iridium.function.DoubleBiFunction;
import dev.sim0n.iridium.function.DoubleObjFunction;
import dev.sim0n.iridium.math.statistic.function.AbstractStatisticFunction;
import dev.sim0n.iridium.math.statistic.function.StatisticFunction;
import dev.sim0n.iridium.math.statistic.function.impl.Mean;
import java.lang.invoke.LambdaMetafactory;
import java.util.Objects;
import java.util.Optional;

public class Variance
extends AbstractStatisticFunction {
    private StatisticFunction m1;
    private DoubleObjFunction<double[]> meanEvaluatorFunc;
    private DoubleBiFunction<double[], Optional<Double>> innerVarianceFunc;

    public Variance() {
        StatisticFunction statisticFunction = this.m1 = new Mean();
        Objects.requireNonNull(statisticFunction);
        this.meanEvaluatorFunc = (DoubleObjFunction)LambdaMetafactory.metafactory(null, null, null, (Ljava/lang/Object;)D, evaluate(double[] ), ([D)D)((StatisticFunction)statisticFunction);
        this.innerVarianceFunc = (DoubleBiFunction)LambdaMetafactory.metafactory(null, null, null, (Ljava/lang/Object;Ljava/lang/Object;)D, lambda$new$1(double[] java.util.Optional ), ([DLjava/util/Optional;)D)((Variance)this);
    }

    public double evaluate(double[] dArray) {
        return this.innerVarianceFunc.apply((Object)dArray, Optional.empty());
    }

    public double evaluate(double[] dArray, double d) {
        return this.innerVarianceFunc.apply((Object)dArray, Optional.of(d));
    }

    

    private  double lambda$new$1(double[] var1, Optional var2) {
        

        throw new IllegalStateException("Decompilation failed");
    }

    private  double lambda$new$0(double d, double d2) {
        return this.square(d2 - d);
    }
}
