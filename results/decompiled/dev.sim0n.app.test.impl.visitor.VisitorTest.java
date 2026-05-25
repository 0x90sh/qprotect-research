package dev.sim0n.app.test.impl.visitor;

import dev.sim0n.app.test.Test;
import dev.sim0n.app.test.impl.visitor.AppVisitor;
import dev.sim0n.app.test.impl.visitor.VisitableApp;
import dev.sim0n.app.test.impl.visitor.Visitor;

public class VisitorTest
implements Test {
    public void run() {
        AppVisitor appVisitor = new AppVisitor();
        VisitableApp visitableApp = new VisitableApp();
        visitableApp.accept((Visitor)appVisitor);
    }
}
