package dev.sim0n.iridium.math.statistic;

import dev.sim0n.iridium.math.statistic.function.StatisticFunction;
import dev.sim0n.iridium.math.statistic.function.impl.Entropy;
import dev.sim0n.iridium.math.statistic.function.impl.Kurtosis;
import dev.sim0n.iridium.math.statistic.function.impl.Max;
import dev.sim0n.iridium.math.statistic.function.impl.Mean;
import dev.sim0n.iridium.math.statistic.function.impl.Midpoint;
import dev.sim0n.iridium.math.statistic.function.impl.Min;
import dev.sim0n.iridium.math.statistic.function.impl.Mode;
import dev.sim0n.iridium.math.statistic.function.impl.Range;
import dev.sim0n.iridium.math.statistic.function.impl.Skewness;
import dev.sim0n.iridium.math.statistic.function.impl.StandardDeviation;
import dev.sim0n.iridium.math.statistic.function.impl.Sum;
import dev.sim0n.iridium.math.statistic.function.impl.Variance;
import java.util.Collection;

public final class Stats {
    private static StatisticFunction ENTROPY = new Entropy();
    private static StatisticFunction KURTOSIS = new Kurtosis();
    private static StatisticFunction MAX = new Max();
    private static StatisticFunction MEAN = new Mean();
    private static StatisticFunction MIDPOINT = new Midpoint();
    private static StatisticFunction MIN = new Min();
    private static StatisticFunction MODE = new Mode();
    private static StatisticFunction RANGE = new Range();
    private static StatisticFunction SKEWNESS = new Skewness();
    private static StatisticFunction STANDARD_DEVIATION = new StandardDeviation();
    private static StatisticFunction SUM = new Sum();
    private static StatisticFunction VARIANCE = new Variance();

    public static double entropy(double[] dArray) {
        return ENTROPY.evaluate(dArray);
    }

    public static double entropy(Collection<? extends Number> collection) {
        return ENTROPY.evaluate(collection);
    }

    public static double kurtosis(double[] dArray) {
        return KURTOSIS.evaluate(dArray);
    }

    public static double kurtosis(Collection<? extends Number> collection) {
        return KURTOSIS.evaluate(collection);
    }

    public static double max(double[] dArray) {
        return MAX.evaluate(dArray);
    }

    public static double max(Collection<? extends Number> collection) {
        return MAX.evaluate(collection);
    }

    public static double mean(double[] dArray) {
        return MEAN.evaluate(dArray);
    }

    public static double mean(Collection<? extends Number> collection) {
        return MEAN.evaluate(collection);
    }

    public static double midpoint(double[] dArray) {
        return MIDPOINT.evaluate(dArray);
    }

    public static double midpoint(Collection<? extends Number> collection) {
        return MIDPOINT.evaluate(collection);
    }

    public static double min(double[] dArray) {
        return MIN.evaluate(dArray);
    }

    public static double min(Collection<? extends Number> collection) {
        return MIN.evaluate(collection);
    }

    public static double mode(double[] dArray) {
        return MODE.evaluate(dArray);
    }

    public static double mode(Collection<? extends Number> collection) {
        return MODE.evaluate(collection);
    }

    public static double range(double[] dArray) {
        return RANGE.evaluate(dArray);
    }

    public static double range(Collection<? extends Number> collection) {
        return RANGE.evaluate(collection);
    }

    public static double skewness(double[] dArray) {
        return SKEWNESS.evaluate(dArray);
    }

    public static double skewness(Collection<? extends Number> collection) {
        return SKEWNESS.evaluate(collection);
    }

    public static double stdDev(double[] dArray) {
        return STANDARD_DEVIATION.evaluate(dArray);
    }

    public static double stdDev(Collection<? extends Number> collection) {
        return STANDARD_DEVIATION.evaluate(collection);
    }

    public static double sum(double[] dArray) {
        return SUM.evaluate(dArray);
    }

    public static double sum(Collection<? extends Number> collection) {
        return SUM.evaluate(collection);
    }

    public static double variance(double[] dArray) {
        return VARIANCE.evaluate(dArray);
    }

    public static double variance(Collection<? extends Number> collection) {
        return VARIANCE.evaluate(collection);
    }

    private Stats() {
        throw new UnsupportedOperationException("This is a utility class and cannot be instantiated");
    }
}
