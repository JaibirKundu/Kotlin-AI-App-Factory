package com.jaibir.aiapp

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Modifier
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.geometry.Size
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.drawscope.drawIntoCanvas
import androidx.compose.ui.graphics.nativeCanvas
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.unit.dp
import java.math.BigDecimal
import java.math.RoundingMode
import java.text.DecimalFormat

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent {
            MaterialTheme(
                colorScheme = if (isSystemInDarkTheme()) darkColorScheme() else lightColorScheme()
            ) {
                Surface(
                    modifier = Modifier.fillMaxSize(),
                    color = MaterialTheme.colorScheme.background
                ) {
                    MainAppScreen()
                }
            }
        }
    }
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun MainAppScreen() {
    var selectedTab by remember { mutableStateOf(0) }
    val tabs = listOf("Converter", "Murabba Boustrophedon")

    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text("Haryana Land & Murabba Tool") },
                colors = TopAppBarDefaults.topAppBarColors(
                    containerColor = MaterialTheme.colorScheme.primaryContainer,
                    titleContentColor = MaterialTheme.colorScheme.onPrimaryContainer
                )
            )
        }
    ) { padding ->
        Column(
            modifier = Modifier
                .fillMaxSize()
                .padding(padding)
        ) {
            ScrollableTabRow(selectedTabIndex = selectedTab) {
                tabs.forEachIndexed { index, title ->
                    Tab(
                        selected = selectedTab == index,
                        onClick = { selectedTab = index },
                        text = { Text(title) }
                    )
                }
            }

            when (selectedTab) {
                0 -> LandConverterScreen()
                1 -> MurabbaGridScreen()
            }
        }
    }
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun LandConverterScreen() {
    var inputValue by remember { mutableStateOf("1") }
    var selectedUnit by remember { mutableStateOf("Kanal") }
    var pricePerAcre by remember { mutableStateOf("1000000") }

    val units = listOf("Kanal", "Marla", "Acre (Killa)", "Sq Feet", "Sq Yards (Gaj)", "Hectare", "Karam")

    // Patwari revenue math conversion logic using BigDecimal for zero rounding error
    // Base unit: Square Feet
    // 1 Karam = 5.5 ft, 1 Sarsahi (Sq Karam) = 30.25 sq ft
    // 1 Marla = 272.25 sq ft (9 Sarsahi)
    // 1 Kanal = 20 Marla = 5,445 sq ft
    // 1 Acre (Killa) = 8 Kanal = 43,560 sq ft
    val sqFeetValue = remember(inputValue, selectedUnit) {
        val input = BigDecimal(inputValue.ifEmpty { "0" })
        when (selectedUnit) {
            "Kanal" -> input.multiply(BigDecimal("5445"))
            "Marla" -> input.multiply(BigDecimal("272.25"))
            "Acre (Killa)" -> input.multiply(BigDecimal("43560"))
            "Sq Feet" -> input
            "Sq Yards (Gaj)" -> input.multiply(BigDecimal("9"))
            "Hectare" -> input.multiply(BigDecimal("107639.1042"))
            "Karam" -> input.multiply(BigDecimal("30.25")) // Sq Karam / Sarsahi
            else -> input
        }
    }

    val kanal = sqFeetValue.divide(BigDecimal("5445"), 4, RoundingMode.HALF_UP)
    val marla = sqFeetValue.divide(BigDecimal("272.25"), 4, RoundingMode.HALF_UP)
    val acre = sqFeetValue.divide(BigDecimal("43560"), 4, RoundingMode.HALF_UP)
    val sqFt = sqFeetValue.setScale(2, RoundingMode.HALF_UP)
    val gaj = sqFeetValue.divide(BigDecimal("9"), 2, RoundingMode.HALF_UP)
    val hectare = sqFeetValue.divide(BigDecimal("107639.1042"), 6, RoundingMode.HALF_UP)

    val formatter = DecimalFormat("#,##,##0.00")
    val totalAmount = remember(acre, pricePerAcre) {
        val rate = BigDecimal(pricePerAcre.ifEmpty { "0" })
        acre.multiply(rate)
    }

    Column(
        modifier = Modifier
            .fillMaxSize()
            .padding(16.dp)
            .verticalScroll(rememberScrollState()),
        verticalArrangement = Arrangement.spacedBy(16.dp)
    ) {
        OutlinedTextField(
            value = inputValue,
            onValueChange = { inputValue = it },
            label = { Text("Enter Land Value") },
            keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Number),
            modifier = Modifier.fillMaxWidth()
        )

        Text("Select Unit:", style = MaterialTheme.typography.titleMedium)
        
        Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
            units.chunked(3).forEach { rowUnits ->
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    horizontalArrangement = Arrangement.spacedBy(8.dp)
                ) {
                    rowUnits.forEach { unit ->
                        Button(
                            onClick = { selectedUnit = unit },
                            colors = ButtonDefaults.buttonColors(
                                containerColor = if (selectedUnit == unit)
                                    MaterialTheme.colorScheme.primary
                                else
                                    MaterialTheme.colorScheme.surfaceVariant,
                                contentColor = if (selectedUnit == unit)
                                    MaterialTheme.colorScheme.onPrimary
                                else
                                    MaterialTheme.colorScheme.onSurfaceVariant
                            ),
                            modifier = Modifier.weight(1f)
                        ) {
                            Text(unit, style = MaterialTheme.typography.bodySmall)
                        }
                    }
                }
            }
        }

        Divider(modifier = Modifier.padding(vertical = 8.dp))

        Text("Converted Results", style = MaterialTheme.typography.titleLarge)

        Card(
            modifier = Modifier.fillMaxWidth(),
            colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.surfaceVariant)
        ) {
            Column(modifier = Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                ResultRow("Acre (Killa):", "$acre")
                ResultRow("Kanal:", "$kanal")
                ResultRow("Marla:", "$marla")
                ResultRow("Square Feet:", "$sqFt")
                ResultRow("Square Yards (Gaj):", "$gaj")
                ResultRow("Hectare:", "$hectare")
            }
        }

        Divider(modifier = Modifier.padding(vertical = 8.dp))

        Text("Live Land Price Calculator", style = MaterialTheme.typography.titleMedium)

        OutlinedTextField(
            value = pricePerAcre,
            onValueChange = { pricePerAcre = it },
            label = { Text("Price per Acre (₹)") },
            keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Number),
            modifier = Modifier.fillMaxWidth()
        )

        Card(
            modifier = Modifier.fillMaxWidth(),
            colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.primaryContainer)
        ) {
            Column(modifier = Modifier.padding(16.dp)) {
                Text("Total Estimated Amount:", style = MaterialTheme.typography.bodyMedium)
                Text(
                    text = "₹ ${formatter.format(totalAmount)}",
                    style = MaterialTheme.typography.headlineMedium,
                    color = MaterialTheme.colorScheme.primary
                )
            }
        }
    }
}

@Composable
fun MurabbaGridScreen() {
    Column(
        modifier = Modifier
            .fillMaxSize()
            .padding(16.dp)
            .verticalScroll(rememberScrollState()),
        verticalArrangement = Arrangement.spacedBy(16.dp)
    ) {
        Text("25-Killa Murabba (Boustrophedon Numbering)", style = MaterialTheme.typography.titleLarge)
        Text(
            "True serpentine numbering (1->5, then 10<-6, 11->15, 20<-16, 21->25)",
            style = MaterialTheme.typography.bodyMedium
        )

        Card(
            modifier = Modifier
                .fillMaxWidth()
                .height(420.dp),
            colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.surfaceVariant)
        ) {
            val primaryColor = MaterialTheme.colorScheme.primary
            val onSurfaceColor = MaterialTheme.colorScheme.onSurface
            val gridBorderColor = MaterialTheme.colorScheme.outline

            Canvas(modifier = Modifier.fillMaxSize().padding(16.dp)) {
                val cols = 5
                val rows = 5
                val cellWidth = size.width / cols
                val cellHeight = size.height / rows

                // Draw grid cells and Boustrophedon numbers
                for (r in 0 until rows) {
                    for (c in 0 until cols) {
                        val killaNum = if (r % 2 == 0) {
                            r * cols + c + 1
                        } else {
                            r * cols + (cols - c)
                        }

                        val left = c * cellWidth
                        val top = r * cellHeight

                        // Draw cell rectangle
                        drawRect(
                            color = if (killaNum % 2 == 0) primaryColor.copy(alpha = 0.15f) else primaryColor.copy(alpha = 0.05f),
                            topLeft = Offset(left, top),
                            size = Size(cellWidth, cellHeight)
                        )
                        drawRect(
                            color = gridBorderColor,
                            topLeft = Offset(left, top),
                            size = Size(cellWidth, cellHeight),
                            style = androidx.compose.ui.graphics.drawscope.Stroke(width = 2f)
                        )

                        // Draw text centered in cell without clipping
                        drawIntoCanvas { canvas ->
                            val paint = android.graphics.Paint().apply {
                                color = android.graphics.Color.BLACK
                                textSize = 42f
                                textAlign = android.graphics.Paint.Align.CENTER
                                isAntiAlias = true
                                // If dark theme, use white text
                            }
                            val x = left + cellWidth / 2f
                            val y = top + cellHeight / 2f + 15f
                            canvas.nativeCanvas.drawText("Killa $killaNum", x, y, paint)
                        }
                    }
                }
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
        Text(text = label, style = MaterialTheme.typography.bodyLarge)
        Text(text = value, style = MaterialTheme.typography.bodyLarge, color = MaterialTheme.colorScheme.primary)
    }
}
