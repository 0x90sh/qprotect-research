package dev.sim0n.app.test.factory;

import Ldev.sim0n.app.test.factory.SimpleTestRepositoryFactory;;
import dev.sim0n.app.test.TestRepository;
import dev.sim0n.app.test.factory.PartitioningTestRepositoryFactory;
import dev.sim0n.app.test.factory.TestRepositoryFactory;
import java.lang.invoke.LambdaMetafactory;
import java.util.function.Function;

public final class SimpleTestRepositoryFactory
extends Enum<SimpleTestRepositoryFactory>
implements TestRepositoryFactory {
    public static  SimpleTestRepositoryFactory INSTANCE = new SimpleTestRepositoryFactory();
    private TestRepositoryFactory innerTestRepositoryFactory = new PartitioningTestRepositoryFactory((Function<Runnable, TestRepository>)LambdaMetafactory.metafactory(null, null, null, (Ljava/lang/Object;)Ljava/lang/Object;, <init>(java.lang.Runnable ), (Ljava/lang/Runnable;)Ldev/sim0n/app/test/TestRepository;)());
    private static  SimpleTestRepositoryFactory[] $VALUES;

    public static SimpleTestRepositoryFactory[] values() {
        Object object = $VALUES.clone();
        return SimpleTestRepositoryFactory[].class;
    }

    public static SimpleTestRepositoryFactory valueOf(String string) {
        SimpleTestRepositoryFactory; simpleTestRepositoryFactory; = Enum.valueOf(SimpleTestRepositoryFactory;.class, string);
        return SimpleTestRepositoryFactory.class;
    }

    public TestRepository build() {
        return this.innerTestRepositoryFactory.build();
    }

    static {
        boolean bl = true;
        SimpleTestRepositoryFactory.class[0] = INSTANCE;
        $VALUES = SimpleTestRepositoryFactory.class;
    }
}
