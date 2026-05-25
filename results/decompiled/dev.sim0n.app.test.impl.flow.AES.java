package dev.sim0n.app.test.impl.flow;

import java.security.InvalidKeyException;
import java.security.NoSuchAlgorithmException;
import javax.crypto.BadPaddingException;
import javax.crypto.Cipher;
import javax.crypto.IllegalBlockSizeException;
import javax.crypto.KeyGenerator;
import javax.crypto.NoSuchPaddingException;
import javax.crypto.SecretKey;

public class AES {
    private static char[] HEX_ARRAY = "0123456789ABCDEF".toCharArray();

    public static void main(String[] stringArray) throws NoSuchAlgorithmException, NoSuchPaddingException, IllegalBlockSizeException, BadPaddingException, InvalidKeyException {
        String string = "Hello World";
        SecretKey secretKey = AES.getSecretEncryptionKey();
        byte[] byArray = AES.encryptText(string, secretKey);
        String string2 = AES.decryptText(byArray, secretKey);
        System.out.println("Original Text: " + string);
        System.out.println("AES Key (Hex Form): " + AES.bytesToHex(secretKey.getEncoded()));
        System.out.println("Encrypted Text (Hex Form): " + AES.bytesToHex(byArray));
        System.out.println("Decrypted Text: " + string2);
    }

    public static SecretKey getSecretEncryptionKey() throws NoSuchAlgorithmException {
        KeyGenerator keyGenerator = KeyGenerator.getInstance("AES");
        keyGenerator.init(128);
        return keyGenerator.generateKey();
    }

    public static byte[] encryptText(String string, SecretKey secretKey) throws NoSuchAlgorithmException, NoSuchPaddingException, InvalidKeyException, IllegalBlockSizeException, BadPaddingException {
        Cipher cipher = Cipher.getInstance("AES");
        cipher.init(1, secretKey);
        return cipher.doFinal(string.getBytes());
    }

    public static String decryptText(byte[] byArray, SecretKey secretKey) throws NoSuchAlgorithmException, NoSuchPaddingException, InvalidKeyException, IllegalBlockSizeException, BadPaddingException {
        Cipher cipher = Cipher.getInstance("AES");
        cipher.init(2, secretKey);
        byte[] byArray2 = cipher.doFinal(byArray);
        return new String(byArray2);
    }

    

    public static String bytesToHex(byte[] var0) {
        

        throw new IllegalStateException("Decompilation failed");
    }
}
