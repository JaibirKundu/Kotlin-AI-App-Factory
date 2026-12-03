package com.jaibir.aiapp

import android.content.Intent
import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.background
import androidx.compose.foundation.clickable
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import java.math.BigDecimal
import java.math.RoundingMode
import java.text.DecimalFormat

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent {
            var hasError by remember { mutableStateOf(false) }
            var errorMessage by remember { mutableStateOf("") }

            try {
                BhumiAiApp()
            } catch (e: Exception) {
                hasError = true
                errorMessage = e.localizedMessage ?: "Unknown error"
            }

            if (hasError) {
                Surface(
                    modifier = Modifier.fillMaxSize(),
                    color = Color(0xFF041E17)
                ) {
                    Column(
                        modifier = Modifier
                            .fillMaxSize()
                            .padding(24.dp),
                        verticalArrangement = Arrangement.Center,
                        horizontalAlignment = Alignment.CenterHorizontally
                    ) {
                        Text(
                            text = "भूमि AI - Recovery Mode",
                            color = Color(0xFFF59E0B),
                            fontSize = 22.sp,
                            fontWeight = FontWeight.Bold
                        )
                        Spacer(modifier = Modifier.height(12.dp))
                        Text(
                            text = "An unexpected error occurred: $errorMessage",
                            color = Color.White,
                            fontSize = 14.sp
                        )
                        Spacer(modifier = Modifier.height(24.dp))
                        Button(
                            onClick = { hasError = false },
                            colors = ButtonDefaults.buttonColors(containerColor = Color(0xFF10B981))
                        ) {
                            Text("Restart App", color = Color.Black, fontWeight = FontWeight.Bold)
                        }
                    }
                }
            }
        }
    }
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun BhumiAiApp() {
    var selectedTab by remember { mutableStateOf(0) }
    val tabs = listOf(
        "रकबा कैल्.",
        "कीमत व हिस्सा",
        "पटवारी नक्शा",
        "इतिहास",
        "भूमि AI"
    )

    Scaffold(
        topBar = {
            TopAppBar(
                title = {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Text("भूमि AI", color = Color(0xFFF59E0B), fontWeight = FontWeight.Bold, fontSize = 20.sp)
                        Spacer(modifier = Modifier.width(8.dp))
                        Text("Bhumi AI", color = Color(0xFF10B981), fontSize = 14.sp)
                    }
                },
                colors = TopAppBarDefaults.topAppBarColors(
                    containerColor = Color(0xFF041E17)
                )
            )
        },
        bottomBar = {
            NavigationBar(
                containerColor = Color(0xFF0A2E24)
            ) {
                tabs.forEachIndexed { index, title ->
                    NavigationBarItem(
                        selected = selectedTab == index,
                        onClick = { selectedTab = index },
                        icon = {
                            Text(
                                text = title.take(2),
                                color = if (selectedTab == index) Color(0xFFF59E0B) else Color.Gray,
                                fontWeight = FontWeight.Bold
                            )
                        },
                        label = {
                            Text(
                                text = title,
                                color = if (selectedTab == index) Color(0xFFF59E0B) else Color.Gray,
                                fontSize = 10.sp,
                                maxLines = 1
                            )
                        }
                    )
                }
            }
        },
        containerColor = Color(0xFF041E17)
    ) { paddingValues ->
        Box(modifier = Modifier.padding(paddingValues)) {
            when (selectedTab) {
                0 -> AreaCalculatorScreen()
                1 -> ValuationAndHissaScreen()
                2 -> PlotShapeScreen()
                3 -> HistoryScreen()
                4 -> AiGuideScreen()
            }
        }
    }
}

@Composable
fun AreaCalculatorScreen() {
    var kanalInput by remember { mutableStateOf("1") }
    var marlaInput by remember { mutableStateOf("0") }

    val kanal = kanalInput.toBigDecimalOrNull() ?: BigDecimal.ZERO
    val marla = marlaInput.toBigDecimalOrNull() ?: BigDecimal.ZERO

    // 1 Kanal = 20 Marla, 1 Marla = 272.25 sq ft, 1 Acre = 8 Kanal = 160 Marla
    val totalMarla = kanal.multiply(BigDecimal(20)).add(marla)
    val sqFeet = totalMarla.multiply(BigDecimal("272.25"))
    val sqYards = sqFeet.divide(BigDecimal("9"), 2, RoundingMode.HALF_UP)
    val acres = totalMarla.divide(BigDecimal("160"), 4, RoundingMode.HALF_UP)
    val hectares = sqFeet.divide(BigDecimal("107639.1"), 4, RoundingMode.HALF_UP)

    Column(
        modifier = Modifier
            .fillMaxSize()
            .padding(16.dp),
        verticalArrangement = Arrangement.spacedBy(16.dp)
    ) {
        Card(
            colors = CardDefaults.cardColors(containerColor = Color(0xFF0A2E24)),
            modifier = Modifier.fillMaxWidth()
        ) {
            Column(modifier = Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
                Text("Haryana Patwari Scale Converter", color = Color(0xFFF59E0B), fontWeight = FontWeight.Bold)
                Row(modifier = Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    OutlinedTextField(
                        value = kanalInput,
                        onValueChange = { kanalInput = it },
                        label = { Text("Kanal", color = Color.LightGray) },
                        keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Number),
                        modifier = Modifier.weight(1f),
                        colors = OutlinedTextFieldDefaults.colors(
                            focusedBorderColor = Color(0xFF10B981),
                            unfocusedBorderColor = Color.Gray,
                            focusedTextColor = Color.White,
                            unfocusedTextColor = Color.White
                        )
                    )
                    OutlinedTextField(
                        value = marlaInput,
                        onValueChange = { marlaInput = it },
                        label = { Text("Marla", color = Color.LightGray) },
                        keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Number),
                        modifier = Modifier.weight(1f),
                        colors = OutlinedTextFieldDefaults.colors(
                            focusedBorderColor = Color(0xFF10B981),
                            unfocusedBorderColor = Color.Gray,
                            focusedTextColor = Color.White,
                            unfocusedTextColor = Color.White
                        )
                    )
                }
            }
        }

        Card(
            colors = CardDefaults.cardColors(containerColor = Color(0xFF0A2E24)),
            modifier = Modifier.fillMaxWidth()
        ) {
            Column(modifier = Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                Text("Converted Results", color = Color(0xFF10B981), fontWeight = FontWeight.Bold)
                ResultRow("Square Feet", "$sqFeet sq.ft")
                ResultRow("Square Yards (Gaj)", "$sqYards Gaj")
                ResultRow("Acre (Killa)", "$acres Killa")
                ResultRow("Hectare", "$hectares Hectare")
                ResultRow("Sarsahi", "${totalMarla.multiply(BigDecimal(9))} Sarsahi")
            }
        }
    }
}

@Composable
fun ValuationAndHissaScreen() {
    var totalRate by remember { mutableStateOf("1000000") }
    var shareNumerator by remember { mutableStateOf("1") }
    var shareDenominator by remember { mutableStateOf("4") }

    val rate = totalRate.toBigDecimalOrNull() ?: BigDecimal.ZERO
    val num = shareNumerator.toBigDecimalOrNull() ?: BigDecimal.ZERO
    val den = shareDenominator.toBigDecimalOrNull() ?: BigDecimal.ONE

    val fractionalShare = if (den.compareTo(BigDecimal.ZERO) != 0) num.divide(den, 4, RoundingMode.HALF_UP) else BigDecimal.ZERO
    val totalAmount = rate.multiply(fractionalShare)
    val formatter = DecimalFormat("#,##,##0.00")

    Column(
        modifier = Modifier
            .fillMaxSize()
            .padding(16.dp),
        verticalArrangement = Arrangement.spacedBy(16.dp)
    ) {
        Card(
            colors = CardDefaults.cardColors(containerColor = Color(0xFF0A2E24)),
            modifier = Modifier.fillMaxWidth()
        ) {
            Column(modifier = Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
                Text("Land Valuation & Hissa Splitter", color = Color(0xFFF59E0B), fontWeight = FontWeight.Bold)
                OutlinedTextField(
                    value = totalRate,
                    onValueChange = { totalRate = it },
                    label = { Text("Total Land Price (₹)", color = Color.LightGray) },
                    keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Number),
                    modifier = Modifier.fillMaxWidth(),
                    colors = OutlinedTextFieldDefaults.colors(
                        focusedBorderColor = Color(0xFF10B981),
                        unfocusedBorderColor = Color.Gray,
                        focusedTextColor = Color.White,
                        unfocusedTextColor = Color.White
                    )
                )
                Row(modifier = Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                    OutlinedTextField(
                        value = shareNumerator,
                        onValueChange = { shareNumerator = it },
                        label = { Text("Share (Ansh)", color = Color.LightGray) },
                        keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Number),
                        modifier = Modifier.weight(1f),
                        colors = OutlinedTextFieldDefaults.colors(
                            focusedBorderColor = Color(0xFF10B981),
                            unfocusedBorderColor = Color.Gray,
                            focusedTextColor = Color.White,
                            unfocusedTextColor = Color.White
                        )
                    )
                    OutlinedTextField(
                        value = shareDenominator,
                        onValueChange = { shareDenominator = it },
                        label = { Text("Total Share (Kul)", color = Color.LightGray) },
                        keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Number),
                        modifier = Modifier.weight(1f),
                        colors = OutlinedTextFieldDefaults.colors(
                            focusedBorderColor = Color(0xFF10B981),
                            unfocusedBorderColor = Color.Gray,
                            focusedTextColor = Color.White,
                            unfocusedTextColor = Color.White
                        )
                    )
                }
            }
        }

        Card(
            colors = CardDefaults.cardColors(containerColor = Color(0xFF0A2E24)),
            modifier = Modifier.fillMaxWidth()
        ) {
            Column(modifier = Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                Text("Share Valuation", color = Color(0xFF10B981), fontWeight = FontWeight.Bold)
                ResultRow("Fractional Share", "$fractionalShare")
                ResultRow("Your Payable Amount", "₹ ${formatter.format(totalAmount)}")
            }
        }
    }
}

@Composable
fun PlotShapeScreen() {
    Column(
        modifier = Modifier
            .fillMaxSize()
            .padding(16.dp),
        verticalArrangement = Arrangement.spacedBy(16.dp)
    ) {
        Card(
            colors = CardDefaults.cardColors(containerColor = Color(0xFF0A2E24)),
            modifier = Modifier.fillMaxWidth()
        ) {
            Column(modifier = Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                Text("Patwari Map & Plot Area", color = Color(0xFFF59E0B), fontWeight = FontWeight.Bold)
                Text("25-Killa Boustrophedon Murabba Grid & Dimension HUD ready.", color = Color.LightGray, fontSize = 14.sp)
                Spacer(modifier = Modifier.height(12.dp))
                Box(
                    modifier = Modifier
                        .fillMaxWidth()
                        .height(180.dp)
                        .background(Color(0xFF041E17)),
                    contentAlignment = Alignment.Center
                ) {
                    Text("Interactive CAD Canvas / Grid View", color = Color(0xFF10B981), fontWeight = FontWeight.Bold)
                }
            }
        }
    }
}

@Composable
fun HistoryScreen() {
    val historyItems = remember { mutableStateOf(listOf("1 Kanal 0 Marla = 5445 sq ft", "8 Kanal = 1 Acre (Killa)", "Share 1/4 of ₹10,00,000 = ₹2,50,000")) }

    Column(
        modifier = Modifier
            .fillMaxSize()
            .padding(16.dp),
        verticalArrangement = Arrangement.spacedBy(16.dp)
    ) {
        Card(
            colors = CardDefaults.cardColors(containerColor = Color(0xFF0A2E24)),
            modifier = Modifier.fillMaxWidth()
        ) {
            Column(modifier = Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                Text("Offline Calculation History", color = Color(0xFFF59E0B), fontWeight = FontWeight.Bold)
                Spacer(modifier = Modifier.height(8.dp))
                LazyColumn(verticalArrangement = Arrangement.spacedBy(8.dp)) {
                    items(historyItems.value) { item ->
                        Card(
                            colors = CardDefaults.cardColors(containerColor = Color(0xFF041E17)),
                            modifier = Modifier.fillMaxWidth()
                        ) {
                            Text(
                                text = item,
                                color = Color.White,
                                modifier = Modifier.padding(12.dp),
                                fontSize = 14.sp
                            )
                        }
                    }
                }
            }
        }
    }
}

@Composable
fun AiGuideScreen() {
    Column(
        modifier = Modifier
            .fillMaxSize()
            .padding(16.dp),
        verticalArrangement = Arrangement.spacedBy(16.dp)
    ) {
        Card(
            colors = CardDefaults.cardColors(containerColor = Color(0xFF0A2E24)),
            modifier = Modifier.fillMaxWidth()
        ) {
            Column(modifier = Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                Text("भूमि AI Guide & Patwari Standards", color = Color(0xFFF59E0B), fontWeight = FontWeight.Bold)
                Spacer(modifier = Modifier.height(8.dp))
                Text("• 1 Karam = 5.5 Feet (66 Inches)\n• 1 Sarsahi = 30.25 Sq. Feet\n• 1 Marla = 9 Sarsahi (272.25 Sq. Feet)\n• 1 Kanal = 20 Marla (5445 Sq. Feet)\n• 1 Killa / Acre = 8 Kanal (43560 Sq. Feet)", color = Color.White, fontSize = 14.sp)
            }
        }
    }
}

@Composable
fun ResultRow(label: String, value: String) {
    Row(
        modifier = Modifier.fillMaxWidth(),
        horizontalArrangement = Arrangement.SpaceBetween
    ) {
        Text(label, color = Color.LightGray, fontSize = 14.sp)
        Text(value, color = Color.White, fontWeight = FontWeight.Bold, fontSize = 14.sp)
    }
}
