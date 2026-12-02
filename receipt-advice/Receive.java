//JAVA 21+
//DEPS com.helger.ubl:ph-ubl21:10.3.0
//DEPS org.glassfish.jaxb:jaxb-runtime:4.0.6

import com.helger.ubl21.UBL21Marshaller;
import java.io.File;
import java.math.BigDecimal;
import java.nio.file.Files;
import java.security.MessageDigest;
import java.util.HashMap;
import java.util.HexFormat;

/** Read a batch of the workshop's single-line UBL documents without posting stock. */
public class Receive {
    record Receipt(String buyer, String supplier, String id) {}
    record OrderLine(String buyer, String supplier, String po, String line, String sku) {}

    public static void main(String[] args) throws Exception {
        if (args.length == 0) throw new IllegalArgumentException("Supply the receipt XML files in arrival order.");
        var seen = new HashMap<Receipt, String>();
        var totals = new HashMap<OrderLine, BigDecimal>();
        var parser = UBL21Marshaller.receiptAdvice();
        for (String argument : args) {
            var file = new File(argument);
            var bytes = Files.readAllBytes(file.toPath());
            var doc = parser.read(bytes);
            if (doc == null || doc.getOrderReference().size() != 1 || doc.getReceiptLine().size() != 1) {
                throw new IllegalArgumentException("Expected one order and one receipt line in " + file);
            }
            var buyer = doc.getDeliveryCustomerParty().getParty().getPartyNameAtIndex(0).getName().getValue();
            var supplier = doc.getDespatchSupplierParty().getParty().getPartyNameAtIndex(0).getName().getValue();
            var reference = new Receipt(buyer, supplier, doc.getID().getValue());
            var line = doc.getReceiptLineAtIndex(0);
            var qty = line.getReceivedQuantity();
            if (qty == null || !"H87".equals(qty.getUnitCode()) || qty.getValue().signum() < 0 || qty.getValue().stripTrailingZeros().scale() > 0) {
                throw new IllegalArgumentException("Expected a whole piece count in " + file);
            }
            var key = new OrderLine(buyer, supplier, doc.getOrderReferenceAtIndex(0).getID().getValue(),
                    line.getOrderLineReference().getLineID().getValue(), line.getItemAtIndex(0).getSellersItemIdentification().getID().getValue());
            var fingerprint = HexFormat.of().formatHex(MessageDigest.getInstance("SHA-256").digest(bytes));
            var previous = seen.putIfAbsent(reference, fingerprint);
            if (previous != null && !previous.equals(fingerprint)) {
                throw new IllegalArgumentException("Receipt ID reused with changed file: " + reference.id());
            }
            if (previous == null) totals.merge(key, qty.getValue(), BigDecimal::add);
            System.out.printf("%s | %s -> %s | %s/%s %s | %s | %s pieces total%n", reference.id(), buyer,
                    supplier, key.po(), key.line(), key.sku(), previous == null ? "received " + qty.getValue() : "already counted", totals.get(key));
        }
    }
}
