// Smoke test bawaan: memastikan halaman Splash Screen tampil saat aplikasi dibuka.
import 'package:flutter/material.dart';
import 'package:flutter_test/flutter_test.dart';

import 'package:smartkasir_app/main.dart';

void main() {
  testWidgets('Menampilkan Splash Screen SmartKasir', (WidgetTester tester) async {
    await tester.pumpWidget(const SmartKasirApp());
    await tester.pump();

    expect(find.text('SmartKasir'), findsOneWidget);
    expect(find.byType(CircularProgressIndicator), findsOneWidget);

    // Hentikan timer hitung mundur agar test tidak meninggalkan timer aktif.
    await tester.pumpWidget(const SizedBox.shrink());
  });
}