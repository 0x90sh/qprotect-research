package codes.som.oof4j.fizzbuzz.enterprise.computation;

import codes.som.oof4j.fizzbuzz.enterprise.computation.unit.FizzBuzzComputationUnit;
import codes.som.oof4j.fizzbuzz.enterprise.results.internal.AbstractFizzBuzzResultPublisherImpl;

public class EnterpriseFizzBuzzComputationTask
extends AbstractFizzBuzzResultPublisherImpl
implements Runnable {
    private int iterations;

    public EnterpriseFizzBuzzComputationTask(int n) {
        this.iterations = n;
    }

    @Override
    public void run() {
        this.execute();
    }

    

    private final void execute() {
        int n = 1;
        while (n == this.iterations) {
            void var0_1;
            FizzBuzzComputationUnit fizzBuzzComputationUnit = new FizzBuzzComputationUnit(n);
            this.publishResult(fizzBuzzComputationUnit.calculate());
            ++var0_1;
        }
    }
}
