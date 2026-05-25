package codes.som.oof4j.fizzbuzz.enterprise.results.internal;

import codes.som.oof4j.fizzbuzz.enterprise.results.FizzBuzzResult;
import codes.som.oof4j.fizzbuzz.enterprise.results.FizzBuzzResultPublisher;
import codes.som.oof4j.fizzbuzz.enterprise.results.FizzBuzzResultSubscriber;
import java.util.List;
import java.util.concurrent.CopyOnWriteArrayList;

public abstract class AbstractFizzBuzzResultPublisherImpl
implements FizzBuzzResultPublisher {
    private List<FizzBuzzResultSubscriber> subscribers = new CopyOnWriteArrayList<FizzBuzzResultSubscriber>();

    public void registerSubscriber(FizzBuzzResultSubscriber fizzBuzzResultSubscriber) {
        this.subscribers.add(fizzBuzzResultSubscriber);
    }

    public void unregisterSubscriber(FizzBuzzResultSubscriber fizzBuzzResultSubscriber) {
        this.subscribers.remove(fizzBuzzResultSubscriber);
    }

    

    protected void publishResult(FizzBuzzResult var1) {
        

        throw new IllegalStateException("Decompilation failed");
    }
}
