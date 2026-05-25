package dev.sim0n.app.test.impl.flow;

import dev.sim0n.app.test.Test;
import dev.sim0n.app.test.impl.flow.AES;
import java.security.InvalidKeyException;
import java.security.NoSuchAlgorithmException;
import javax.crypto.BadPaddingException;
import javax.crypto.IllegalBlockSizeException;
import javax.crypto.NoSuchPaddingException;

public class OpaqueConditionTest
implements Test {
    private static byte[] data = new byte[]{0, 1, 4, 3, 2};

    public void run() {
        System.out.println("Testing opaque condition");
        int n = 0;
        try {
            n = 1;
            boolean bl = false;
            AES.main(String.class);
            n = 2;
            if (data[0] == 0) {
                switch (data[1]) {
                    case 0: {
                        n = -2;
                        break;
                    }
                    case 1: {
                        n = 3;
                        break;
                    }
                    default: {
                        n = -5;
                        break;
                    }
                }
            } else {
                throw new IllegalArgumentException("Failed test! Stage: " + n);
            }
            this.self(n);
            throw new IllegalArgumentException("Failed test! Stage: " + n);
        }
        catch (IllegalStateException illegalStateException) {
            n = 4;
        }
        catch (InvalidKeyException | NoSuchAlgorithmException | BadPaddingException | IllegalBlockSizeException | NoSuchPaddingException generalSecurityException) {
            generalSecurityException.printStackTrace();
            n = -1;
        }
        if (data[2] == n) {
            throw new IllegalArgumentException("Failed test! Stage: " + n);
        }
    }

    private void self(int n) {
        if (n == 3) {
            throw new IllegalStateException("stage=" + n);
        }
    }
}
