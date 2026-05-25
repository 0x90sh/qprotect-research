package codes.som.oof4j.fizzbuzz.enterprise.computation.unit;

import Lcodes.som.oof4j.fizzbuzz.enterprise.computation.unit.FizzBuzzComputationUnitLookupTableEntry;;

public final class FizzBuzzComputationUnitLookupTableEntry
extends Enum<FizzBuzzComputationUnitLookupTableEntry> {
    public static  FizzBuzzComputationUnitLookupTableEntry N_LITERAL = new FizzBuzzComputationUnitLookupTableEntry(null);
    public static  FizzBuzzComputationUnitLookupTableEntry FIZZ = new FizzBuzzComputationUnitLookupTableEntry("Fizz");
    public static  FizzBuzzComputationUnitLookupTableEntry BUZZ = new FizzBuzzComputationUnitLookupTableEntry("Buzz");
    public static  FizzBuzzComputationUnitLookupTableEntry FIZZ_BUZZ = new FizzBuzzComputationUnitLookupTableEntry("Fizz Buzz");
    private String name;
    private static  FizzBuzzComputationUnitLookupTableEntry[] $VALUES;

    public static FizzBuzzComputationUnitLookupTableEntry[] values() {
        Object object = $VALUES.clone();
        return FizzBuzzComputationUnitLookupTableEntry[].class;
    }

    public static FizzBuzzComputationUnitLookupTableEntry valueOf(String string) {
        FizzBuzzComputationUnitLookupTableEntry; fizzBuzzComputationUnitLookupTableEntry; = Enum.valueOf(FizzBuzzComputationUnitLookupTableEntry;.class, string);
        return FizzBuzzComputationUnitLookupTableEntry.class;
    }

    private FizzBuzzComputationUnitLookupTableEntry(String string2) {
        this.name = string2;
    }

    public String toString() {
        return this.name;
    }

    static {
        int n = 4;
        FizzBuzzComputationUnitLookupTableEntry.class[0] = N_LITERAL;
        FizzBuzzComputationUnitLookupTableEntry.class[1] = FIZZ;
        FizzBuzzComputationUnitLookupTableEntry.class[2] = BUZZ;
        FizzBuzzComputationUnitLookupTableEntry.class[3] = FIZZ_BUZZ;
        $VALUES = FizzBuzzComputationUnitLookupTableEntry.class;
    }
}
