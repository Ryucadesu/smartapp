
// Halaman Riwayat Transaksi, Analitik Penjualan,
// Pencarian dan Filter SmartKasir

import 'package:flutter/material.dart';
import 'package:intl/intl.dart';

import '../helpers/database_helper.dart';
import '../models/transaksi.dart';

class RiwayatTransaksiPage extends StatefulWidget {
  const RiwayatTransaksiPage({super.key});

  @override
  State<RiwayatTransaksiPage> createState() =>
      _RiwayatTransaksiPageState();
}

class _RiwayatTransaksiPageState
    extends State<RiwayatTransaksiPage> {
  static const Color _navy = Color(0xFF1E3A8A);

  final _currency = NumberFormat.currency(
    locale: 'id_ID',
    symbol: 'Rp ',
    decimalDigits: 0,
  );

  final TextEditingController _searchController =
      TextEditingController();

  late Future<List<Transaksi>> _transaksiFuture;
  late Future<Map<String, dynamic>> _omzetFuture;

  String _keyword = '';
  String _filterTanggal = 'Semua';

  final List<String> _filterList = [
    'Semua',
    'Hari Ini',
    'Bulan Ini',
  ];

  @override
  void initState() {
    super.initState();
    _muatDataRiwayat();
  }

  @override
  void dispose() {
    _searchController.dispose();
    super.dispose();
  }

  // Memuat data transaksi dan omzet
  void _muatDataRiwayat() {
    setState(() {
      _transaksiFuture =
          DatabaseHelper.instance.getAllTransaksi();

      _omzetFuture =
          DatabaseHelper.instance.getRingkasanOmzetHariIni();
    });
  }

  // Format tanggal
  String _formatTanggal(String tanggal) {
    try {
      final dt = DateTime.parse(tanggal);
      return DateFormat('dd MMM yyyy, HH:mm').format(dt);
    } catch (_) {
      return tanggal;
    }
  }

  // Filter transaksi berdasarkan tanggal dan pencarian
  List<Transaksi> _filterTransaksi(List<Transaksi> daftar) {
    final sekarang = DateTime.now();

    return daftar.where((trx) {
      final tanggal = DateTime.tryParse(trx.tanggalTransaksi);

      if (tanggal == null) return false;

      bool cocokTanggal = true;

      if (_filterTanggal == 'Hari Ini') {
        cocokTanggal =
            tanggal.year == sekarang.year &&
            tanggal.month == sekarang.month &&
            tanggal.day == sekarang.day;
      } else if (_filterTanggal == 'Bulan Ini') {
        cocokTanggal =
            tanggal.year == sekarang.year &&
            tanggal.month == sekarang.month;
      }

      final kata = _keyword.toLowerCase();

      final cocokPencarian =
          trx.nomorFaktur.toLowerCase().contains(kata) ||
          (trx.namaKaryawan ?? '').toLowerCase().contains(kata) ||
          (trx.namaPelanggan ?? '').toLowerCase().contains(kata) ||
          trx.metodePembayaran.toLowerCase().contains(kata);

      return cocokTanggal && cocokPencarian;
    }).toList();
  }

  // Menghitung statistik seluruh transaksi
  double _hitungTotalPendapatan(List<Transaksi> daftar) {
    return daftar.fold(
      0.0,
      (total, trx) => total + trx.totalBelanja,
    );
  }

  int _hitungTotalItem(List<Transaksi> daftar) {
    return daftar.fold(
      0,
      (total, trx) => total + trx.totalItem,
    );
  }

  // Detail transaksi
  Future<void> _tampilkanDetailTransaksi(
    Transaksi trx,
  ) async {
    if (trx.id == null) return;

    try {
      final details = await DatabaseHelper.instance
          .getDetailTransaksi(trx.id!);

      if (!mounted) return;

      showDialog(
        context: context,
        builder: (ctx) {
          return AlertDialog(
            shape: RoundedRectangleBorder(
              borderRadius: BorderRadius.circular(16),
            ),
            title: Row(
              children: [
                const Icon(
                  Icons.receipt_long,
                  color: _navy,
                ),
                const SizedBox(width: 8),
                Expanded(
                  child: Text(
                    trx.nomorFaktur,
                    style: const TextStyle(
                      fontSize: 15,
                      fontWeight: FontWeight.bold,
                    ),
                  ),
                ),
              ],
            ),
            content: SingleChildScrollView(
              child: Column(
                mainAxisSize: MainAxisSize.min,
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    'Waktu: ${_formatTanggal(trx.tanggalTransaksi)}',
                    style: const TextStyle(fontSize: 12),
                  ),
                  Text(
                    'Kasir: ${trx.namaKaryawan ?? "Kasir"}',
                    style: const TextStyle(fontSize: 12),
                  ),
                  Text(
                    'Pelanggan: ${trx.namaPelanggan ?? "Pelanggan Umum"}',
                    style: const TextStyle(fontSize: 12),
                  ),
                  Text(
                    'Metode: ${trx.metodePembayaran}',
                    style: const TextStyle(
                      fontSize: 12,
                      fontWeight: FontWeight.bold,
                    ),
                  ),

                  const Divider(height: 24),

                  const Text(
                    'Rincian Belanja',
                    style: TextStyle(
                      fontWeight: FontWeight.bold,
                      fontSize: 14,
                    ),
                  ),

                  const SizedBox(height: 8),

                  if (details.isEmpty)
                    const Text(
                      'Tidak ada rincian produk.',
                      style: TextStyle(color: Colors.grey),
                    ),

                  ...details.map(
                    (d) => Padding(
                      padding: const EdgeInsets.symmetric(
                        vertical: 5,
                      ),
                      child: Row(
                        children: [
                          Expanded(
                            child: Column(
                              crossAxisAlignment:
                                  CrossAxisAlignment.start,
                              children: [
                                Text(
                                  d.namaProduk,
                                  style: const TextStyle(
                                    fontSize: 12,
                                    fontWeight: FontWeight.bold,
                                  ),
                                ),
                                Text(
                                  '${_currency.format(d.hargaSatuan)} x ${d.jumlahQty}',
                                  style: const TextStyle(
                                    fontSize: 11,
                                    color: Colors.grey,
                                  ),
                                ),
                              ],
                            ),
                          ),
                          Text(
                            _currency.format(d.subtotal),
                            style: const TextStyle(
                              fontSize: 12,
                              fontWeight: FontWeight.bold,
                            ),
                          ),
                        ],
                      ),
                    ),
                  ),

                  const Divider(height: 24),

                  _barisDetail(
                    'Total Belanja',
                    _currency.format(trx.totalBelanja),
                    tebal: true,
                  ),

                  _barisDetail(
                    'Nominal Bayar',
                    _currency.format(trx.nominalBayar),
                  ),

                  _barisDetail(
                    'Kembalian',
                    _currency.format(trx.nominalKembali),
                  ),
                ],
              ),
            ),
            actions: [
              TextButton(
                onPressed: () => Navigator.pop(ctx),
                child: const Text('Tutup'),
              ),
            ],
          );
        },
      );
    } catch (e) {
      if (!mounted) return;

      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(
          content: Text('Gagal memuat detail transaksi: $e'),
          backgroundColor: Colors.red,
        ),
      );
    }
  }

  Widget _barisDetail(
    String judul,
    String nilai, {
    bool tebal = false,
  }) {
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 4),
      child: Row(
        mainAxisAlignment: MainAxisAlignment.spaceBetween,
        children: [
          Text(
            '$judul:',
            style: TextStyle(
              fontSize: 12,
              fontWeight:
                  tebal ? FontWeight.bold : FontWeight.normal,
            ),
          ),
          Text(
            nilai,
            style: TextStyle(
              fontSize: 12,
              fontWeight:
                  tebal ? FontWeight.bold : FontWeight.normal,
              color: tebal ? _navy : Colors.black87,
            ),
          ),
        ],
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: Colors.grey.shade50,
      appBar: AppBar(
        title: const Text('Riwayat Penjualan'),
        centerTitle: true,
        actions: [
          IconButton(
            icon: const Icon(Icons.refresh),
            tooltip: 'Segarkan Data',
            onPressed: _muatDataRiwayat,
          ),
        ],
      ),

      body: RefreshIndicator(
        onRefresh: () async {
          _muatDataRiwayat();
          await Future.wait([
            _transaksiFuture,
            _omzetFuture,
          ]);
        },

        child: SingleChildScrollView(
          physics: const AlwaysScrollableScrollPhysics(),
          padding: const EdgeInsets.all(16),

          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              _buildBannerOmzet(),

              const SizedBox(height: 20),

              _buildAnalitikPenjualan(),

              const SizedBox(height: 22),

              const Text(
                'Daftar Faktur Transaksi',
                style: TextStyle(
                  fontSize: 16,
                  fontWeight: FontWeight.bold,
                  color: _navy,
                ),
              ),

              const SizedBox(height: 12),

              _buildPencarian(),

              const SizedBox(height: 12),

              _buildFilterTanggal(),

              const SizedBox(height: 14),

              _buildDaftarFaktur(),
            ],
          ),
        ),
      ),
    );
  }

  // Banner omzet hari ini
  Widget _buildBannerOmzet() {
    return FutureBuilder<Map<String, dynamic>>(
      future: _omzetFuture,

      builder: (context, snapshot) {
        if (snapshot.hasError) {
          return _kartuError(
            'Gagal memuat omzet hari ini',
          );
        }

        final omzet =
            (snapshot.data?['total_omzet'] ?? 0) as num;

        final totalTrx =
            snapshot.data?['total_transaksi'] ?? 0;

        final totalItem =
            snapshot.data?['total_item_terjual'] ?? 0;

        return Card(
          elevation: 2,
          color: _navy,
          shape: RoundedRectangleBorder(
            borderRadius: BorderRadius.circular(16),
          ),

          child: Padding(
            padding: const EdgeInsets.all(18),

            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Row(
                  mainAxisAlignment:
                      MainAxisAlignment.spaceBetween,
                  children: [
                    const Text(
                      'Omzet Penjualan Hari Ini',
                      style: TextStyle(
                        color: Colors.white70,
                        fontSize: 12,
                      ),
                    ),

                    Text(
                      DateFormat('dd MMM yyyy')
                          .format(DateTime.now()),
                      style: const TextStyle(
                        color: Colors.white,
                        fontSize: 10,
                      ),
                    ),
                  ],
                ),

                const SizedBox(height: 10),

                Text(
                  _currency.format(omzet),
                  style: const TextStyle(
                    color: Colors.white,
                    fontSize: 26,
                    fontWeight: FontWeight.bold,
                  ),
                ),

                const Divider(
                  color: Colors.white24,
                  height: 26,
                ),

                Row(
                  children: [
                    Expanded(
                      child: _statistikPutih(
                        'Total Transaksi',
                        '$totalTrx Faktur',
                      ),
                    ),

                    Expanded(
                      child: _statistikPutih(
                        'Produk Terjual',
                        '$totalItem Pcs',
                      ),
                    ),
                  ],
                ),

                if (snapshot.connectionState ==
                    ConnectionState.waiting)
                  const Padding(
                    padding: EdgeInsets.only(top: 10),
                    child: LinearProgressIndicator(),
                  ),
              ],
            ),
          ),
        );
      },
    );
  }

  Widget _statistikPutih(String judul, String nilai) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Text(
          judul,
          style: const TextStyle(
            color: Colors.white70,
            fontSize: 11,
          ),
        ),
        const SizedBox(height: 4),
        Text(
          nilai,
          style: const TextStyle(
            color: Colors.white,
            fontSize: 14,
            fontWeight: FontWeight.bold,
          ),
        ),
      ],
    );
  }

  // Analitik seluruh transaksi
  Widget _buildAnalitikPenjualan() {
    return FutureBuilder<List<Transaksi>>(
      future: _transaksiFuture,

      builder: (context, snapshot) {
        final daftar = snapshot.data ?? [];

        final pendapatan =
            _hitungTotalPendapatan(daftar);

        final jumlahItem =
            _hitungTotalItem(daftar);

        return Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            const Text(
              'Analitik Keseluruhan Penjualan',
              style: TextStyle(
                fontSize: 15,
                fontWeight: FontWeight.bold,
                color: _navy,
              ),
            ),

            const SizedBox(height: 12),

            Row(
              children: [
                Expanded(
                  child: _kartuAnalitik(
                    icon: Icons.payments_outlined,
                    judul: 'Total Pendapatan',
                    nilai: _currency.format(pendapatan),
                    warna: Colors.green,
                  ),
                ),

                const SizedBox(width: 10),

                Expanded(
                  child: _kartuAnalitik(
                    icon: Icons.receipt_long_outlined,
                    judul: 'Total Transaksi',
                    nilai: '${daftar.length} Faktur',
                    warna: Colors.blue,
                  ),
                ),
              ],
            ),

            const SizedBox(height: 10),

            _kartuAnalitik(
              icon: Icons.inventory_2_outlined,
              judul: 'Total Produk Terjual',
              nilai: '$jumlahItem Pcs',
              warna: Colors.orange,
            ),
          ],
        );
      },
    );
  }

  Widget _kartuAnalitik({
    required IconData icon,
    required String judul,
    required String nilai,
    required Color warna,
  }) {
    return Card(
      elevation: 1,
      color: Colors.white,
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(12),
      ),

      child: Padding(
        padding: const EdgeInsets.all(14),

        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Icon(icon, color: warna, size: 24),

            const SizedBox(height: 10),

            Text(
              judul,
              style: const TextStyle(
                color: Colors.grey,
                fontSize: 11,
              ),
            ),

            const SizedBox(height: 5),

            Text(
              nilai,
              style: const TextStyle(
                color: _navy,
                fontWeight: FontWeight.bold,
                fontSize: 14,
              ),
            ),
          ],
        ),
      ),
    );
  }

  // Pencarian faktur
  Widget _buildPencarian() {
    return TextField(
      controller: _searchController,

      decoration: InputDecoration(
        hintText: 'Cari faktur, kasir, atau pelanggan...',
        prefixIcon: const Icon(
          Icons.search,
          color: _navy,
        ),

        suffixIcon: _keyword.isNotEmpty
            ? IconButton(
                icon: const Icon(Icons.clear),
                onPressed: () {
                  _searchController.clear();

                  setState(() {
                    _keyword = '';
                  });
                },
              )
            : null,

        filled: true,
        fillColor: Colors.white,

        border: OutlineInputBorder(
          borderRadius: BorderRadius.circular(12),
          borderSide: BorderSide(
            color: Colors.grey.shade300,
          ),
        ),

        enabledBorder: OutlineInputBorder(
          borderRadius: BorderRadius.circular(12),
          borderSide: BorderSide(
            color: Colors.grey.shade300,
          ),
        ),
      ),

      onChanged: (value) {
        setState(() {
          _keyword = value;
        });
      },
    );
  }

  // Filter tanggal
  Widget _buildFilterTanggal() {
    return Wrap(
      spacing: 8,

      children: _filterList.map((filter) {
        final terpilih = _filterTanggal == filter;

        return ChoiceChip(
          label: Text(filter),
          selected: terpilih,
          selectedColor: _navy,

          backgroundColor: Colors.white,

          labelStyle: TextStyle(
            color: terpilih
                ? Colors.white
                : Colors.black87,
            fontSize: 12,
            fontWeight: terpilih
                ? FontWeight.bold
                : FontWeight.normal,
          ),

          onSelected: (selected) {
            if (selected) {
              setState(() {
                _filterTanggal = filter;
              });
            }
          },
        );
      }).toList(),
    );
  }

  // Daftar faktur
  Widget _buildDaftarFaktur() {
    return FutureBuilder<List<Transaksi>>(
      future: _transaksiFuture,

      builder: (context, snapshot) {
        if (snapshot.connectionState ==
            ConnectionState.waiting) {
          return const Center(
            child: Padding(
              padding: EdgeInsets.all(30),
              child: CircularProgressIndicator(),
            ),
          );
        }

        if (snapshot.hasError) {
          return _kartuError(
            'Terjadi kesalahan: ${snapshot.error}',
          );
        }

        final semuaTransaksi = snapshot.data ?? [];

        final daftar =
            _filterTransaksi(semuaTransaksi);

        if (daftar.isEmpty) {
          return Center(
            child: Padding(
              padding: const EdgeInsets.symmetric(
                vertical: 40,
              ),

              child: Column(
                children: [
                  Icon(
                    Icons.receipt_long_outlined,
                    size: 60,
                    color: Colors.grey.shade400,
                  ),

                  const SizedBox(height: 10),

                  Text(
                    semuaTransaksi.isEmpty
                        ? 'Belum ada transaksi tercatat'
                        : 'Transaksi tidak ditemukan',

                    style: TextStyle(
                      color: Colors.grey.shade600,
                    ),
                  ),
                ],
              ),
            ),
          );
        }

        return Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(
              '${daftar.length} transaksi ditemukan',
              style: const TextStyle(
                fontSize: 11,
                color: Colors.grey,
              ),
            ),

            const SizedBox(height: 8),

            ListView.separated(
              shrinkWrap: true,
              physics:
                  const NeverScrollableScrollPhysics(),

              itemCount: daftar.length,

              separatorBuilder: (_, _) =>
                  const SizedBox(height: 10),

              itemBuilder: (context, index) {
                final trx = daftar[index];

                final tunai =
                    trx.metodePembayaran == 'TUNAI';

                return Card(
                  elevation: 1,
                  color: Colors.white,

                  shape: RoundedRectangleBorder(
                    borderRadius:
                        BorderRadius.circular(12),
                  ),

                  child: ListTile(
                    onTap: () =>
                        _tampilkanDetailTransaksi(trx),

                    contentPadding:
                        const EdgeInsets.symmetric(
                      horizontal: 14,
                      vertical: 8,
                    ),

                    leading: CircleAvatar(
                      backgroundColor:
                          _navy.withValues(alpha: 0.1),

                      child: const Icon(
                        Icons.point_of_sale,
                        color: _navy,
                      ),
                    ),

                    title: Row(
                      children: [
                        Expanded(
                          child: Text(
                            trx.nomorFaktur,
                            style: const TextStyle(
                              fontWeight: FontWeight.bold,
                              fontSize: 12,
                            ),
                            overflow: TextOverflow.ellipsis,
                          ),
                        ),

                        Container(
                          padding:
                              const EdgeInsets.symmetric(
                            horizontal: 7,
                            vertical: 3,
                          ),

                          decoration: BoxDecoration(
                            color: tunai
                                ? Colors.green.shade50
                                : Colors.blue.shade50,

                            borderRadius:
                                BorderRadius.circular(5),
                          ),

                          child: Text(
                            trx.metodePembayaran,
                            style: TextStyle(
                              fontSize: 9,
                              fontWeight: FontWeight.bold,
                              color: tunai
                                  ? Colors.green.shade800
                                  : Colors.blue.shade800,
                            ),
                          ),
                        ),
                      ],
                    ),

                    subtitle: Column(
                      crossAxisAlignment:
                          CrossAxisAlignment.start,

                      children: [
                        const SizedBox(height: 5),

                        Text(
                          _formatTanggal(
                            trx.tanggalTransaksi,
                          ),
                          style: const TextStyle(
                            fontSize: 10,
                            color: Colors.grey,
                          ),
                        ),

                        Text(
                          'Kasir: ${trx.namaKaryawan ?? "-"}',
                          style: const TextStyle(
                            fontSize: 10,
                            color: Colors.black54,
                          ),
                        ),

                        Text(
                          'Pelanggan: ${trx.namaPelanggan ?? "Umum"}',
                          style: const TextStyle(
                            fontSize: 10,
                            color: Colors.black54,
                          ),
                        ),

                        Text(
                          '${trx.totalItem} Item • Lihat Detail',
                          style: const TextStyle(
                            fontSize: 10,
                            color: Colors.blue,
                          ),
                        ),
                      ],
                    ),

                    trailing: Text(
                      _currency.format(trx.totalBelanja),
                      style: const TextStyle(
                        fontWeight: FontWeight.bold,
                        color: _navy,
                        fontSize: 12,
                      ),
                    ),
                  ),
                );
              },
            ),
          ],
        );
      },
    );
  }

  Widget _kartuError(String pesan) {
    return Container(
      width: double.infinity,
      padding: const EdgeInsets.all(16),

      decoration: BoxDecoration(
        color: Colors.red.shade50,
        borderRadius: BorderRadius.circular(12),
      ),

      child: Text(
        pesan,
        style: TextStyle(
          color: Colors.red.shade800,
          fontSize: 12,
        ),
      ),
    );
  }
}
