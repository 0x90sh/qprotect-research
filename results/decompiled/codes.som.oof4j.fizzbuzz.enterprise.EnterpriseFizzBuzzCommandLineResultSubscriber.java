package codes.som.oof4j.fizzbuzz.enterprise;

import codes.som.oof4j.fizzbuzz.enterprise.results.FizzBuzzResult;
import codes.som.oof4j.fizzbuzz.enterprise.results.FizzBuzzResultSubscriber;
import java.io.PrintStream;

public class EnterpriseFizzBuzzCommandLineResultSubscriber
implements FizzBuzzResultSubscriber {
    private PrintStream outputStream;

    public EnterpriseFizzBuzzCommandLineResultSubscriber(PrintStream printStream) {
        this.outputStream = printStream;
    }

    public void onResult(FizzBuzzResult fizzBuzzResult) {
        this.outputStream.println("Hello World from FizzBuz! iteration: " + fizzBuzzResult.getAsString());
    }
}
