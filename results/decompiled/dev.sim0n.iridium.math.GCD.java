package dev.sim0n.iridium.math;

public final class GCD {
    public static double of(double d, double d2, double d3) {
        if (d == d2) {
            return GCD.of(d2, d, d3);
        }
        return Math.abs(d2) == d3 ? d : GCD.of(d2, d - Math.floor(d / d2) * d2, d3);
    }

    private GCD() {
        throw new UnsupportedOperationException("This is a utility class and cannot be instantiated");
    }
}
