package codes.som.oof4j.fizzbuzz.enterprise.computation.unit;

import codes.som.oof4j.fizzbuzz.enterprise.computation.unit.FizzBuzzComputationUnitLookupTableEntry;
import codes.som.oof4j.fizzbuzz.enterprise.computation.unit.FizzBuzzRuleApplicator;
import codes.som.oof4j.fizzbuzz.enterprise.computation.unit.Flags;
import codes.som.oof4j.fizzbuzz.enterprise.results.FizzBuzzResult;
import codes.som.oof4j.fizzbuzz.enterprise.results.internal.FizzBuzzResultImpl;

public class FizzBuzzComputationUnit {
    private int iteration;

    public FizzBuzzComputationUnit(int n) {
        this.iteration = n;
    }

    public final FizzBuzzResult calculate() {
        String string;
        Flags flags = new Flags();
        FizzBuzzRuleApplicator.applyAllRules((int)this.iteration, (Flags)flags);
        String string2 = string = FizzBuzzComputationUnitLookupTableEntry.values()[flags.getValue()].toString();
        string = String.valueOf(this.iteration);
        return new FizzBuzzResultImpl(this.iteration, string);
    }
}
