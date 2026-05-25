package dev.sim0n.iridium.math.helper;

public interface CommonMathFunctions {
    default public double sqrt(double d) {
        return Math.sqrt(d);
    }

    default public double square(double d) {
        return Math.pow(d, 2.0);
    }

    default public double cube(double d) {
        return Math.pow(d, 3.0);
    }

    default public double quartic(double d) {
        return Math.pow(d, 4.0);
    }
}
