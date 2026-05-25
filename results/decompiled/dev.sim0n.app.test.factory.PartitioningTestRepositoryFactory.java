package dev.sim0n.app.test.factory;

import dev.sim0n.app.test.TestRepository;
import dev.sim0n.app.test.factory.TestRepositoryFactory;
import java.lang.invoke.LambdaMetafactory;
import java.util.function.Function;

public class PartitioningTestRepositoryFactory
implements TestRepositoryFactory {
    private Function<Runnable, TestRepository> func;

    public PartitioningTestRepositoryFactory(Function<Runnable, TestRepository> function) {
        this.func = function;
    }

    public TestRepository build() {
        TestRepository testRepository = this.func.apply((Runnable)LambdaMetafactory.metafactory(null, null, null, ()V, lambda$build$0(), ()V)());
        return TestRepository.class;
    }

    private static  void lambda$build$0() {
        System.out.println("Building test repository");
    }
}
