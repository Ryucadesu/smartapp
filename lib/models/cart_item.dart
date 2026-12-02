// Model item keranjang belanja kasir POS SmartKasir
import 'produk.dart';

class CartItem {
  // Produk yang dipilih dari katalog
  final Produk produk;

  // Jumlah yang dibeli
  int kuantiti;

  CartItem({
    required this.produk,
    this.kuantiti = 1,
  });

  // Subtotal = harga jual x jumlah beli
  double get subtotal => produk.hargaJual * kuantiti;

  // Tambah kuantiti, tapi tidak boleh melebihi stok
  bool tambahKuantiti() {
    if (kuantiti < produk.stok) {
      kuantiti++;
      return true;
    }
    return false;
  }

  // Kurangi kuantiti, minimal 1
  bool kurangiKuantiti() {
    if (kuantiti > 1) {
      kuantiti--;
      return true;
    }
    return false;
  }
}