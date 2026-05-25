package dev.sim0n.app.test.impl.fizzbuzz;

import codes.som.oof4j.fizzbuzz.enterprise.EnterpriseFizzBuzzCommandLineResultSubscriber;
import codes.som.oof4j.fizzbuzz.enterprise.EnterpriseFizzBuzzExecutionEnvironment;
import codes.som.oof4j.fizzbuzz.enterprise.computation.EnterpriseFizzBuzzComputationFactory;
import codes.som.oof4j.fizzbuzz.enterprise.computation.EnterpriseFizzBuzzComputationTask;
import codes.som.oof4j.fizzbuzz.enterprise.results.FizzBuzzResultPublisher;
import codes.som.oof4j.fizzbuzz.enterprise.results.FizzBuzzResultSubscriber;
import dev.sim0n.app.test.Test;

public class FizzBuzzTest
implements Test {
    public void run() {
        EnterpriseFizzBuzzComputationTask enterpriseFizzBuzzComputationTask;
        EnterpriseFizzBuzzExecutionEnvironment.getInstance().setIterations(2);
        EnterpriseFizzBuzzComputationTask enterpriseFizzBuzzComputationTask2 = enterpriseFizzBuzzComputationTask = EnterpriseFizzBuzzComputationFactory.buildComputationTask();
        FizzBuzzResultPublisher.class.registerSubscriber((FizzBuzzResultSubscriber)new EnterpriseFizzBuzzCommandLineResultSubscriber(System.out));
        enterpriseFizzBuzzComputationTask.run();
    }
}
