package codes.som.oof4j.fizzbuzz.enterprise.results.internal;

import codes.som.oof4j.fizzbuzz.enterprise.results.FizzBuzzResult;

public class FizzBuzzResultImpl
implements FizzBuzzResult {
    private int flags;
    private String representation;

    public FizzBuzzResultImpl(int n, String string) {
        this.flags = n;
        this.representation = string;
    }

    public int getNumber() {
        return this.flags;
    }

    public String getAsString() {
        return this.representation;
    }
}
