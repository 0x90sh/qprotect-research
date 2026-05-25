package dev.sim0n.app.test.impl.evaluation;

import java.util.function.Consumer;

public class Evaluation<T extends Number> {
    private T first;
    private T second;
    private Consumer<T> evaluator;

    public T getFirst() {
        return this.first;
    }

    public T getSecond() {
        return this.second;
    }

    public Consumer<T> getEvaluator() {
        return this.evaluator;
    }

    public Evaluation(T t, T t2, Consumer<T> consumer) {
        this.first = t;
        this.second = t2;
        this.evaluator = consumer;
    }
}
