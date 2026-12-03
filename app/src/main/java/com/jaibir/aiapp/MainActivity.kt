package com.jaibir.aiapp

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.text.KeyboardOptions
import androidx.compose.foundation.verticalScroll
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Calculate
import androidx.compose.material.icons.filled.Refresh
import androidx.compose.material.icons.filled.Share
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.unit.dp
import java.math.BigDecimal
import java.math.RoundingMode
import java.text.DecimalFormat

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent {
            MaterialTheme {
                Surface(
                    modifier = Modifier.fillMaxSize(),
                    color = MaterialTheme.colorScheme.background
                ) {
                    LandConverterScreen()
                }
            }
        }
    }
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun LandConverterScreen() {
    var inputVal by remember { mutableStateOf("1") }
    var selectedUnit by remember { mutableStateOf("Acre (Killa)") }
    var ratePerUnit by remember { mutableStateOf("500000") }

    val units = listOf("Acre (Killa)", "Kanal", "Marla", "Karam", "Square Feet", "Square Yards (Gaj)", "Hectare")

    // Conversion factors to Square Feet (Base)
    // 1 Acre = 43560 sq ft
    // 1 Kanal = 5445 sq ft
    // 1 Marla = 272.25 sq ft
    // 1 Karam = 5.5 ft -> Square Karam = 30.25 sq ft (Sarsahi) -> Marla = 9 Sarsahi
    // 1 Gaj = 9 sq ft
    // 1 Hectare = 107639.1 sq ft
    val sqFtPerUnit = mapOf(
        "Acre (Killa)" to BigDecimal("43560"),
        "Kanal" to BigDecimal("5445"),
        "Marla" to BigDecimal("272.25"),
        "Karam" to BigDecimal("30.25"), // Sarsahi
        "Square Feet" to BigDecimal("1"),
        "Square Yards (Gaj)" to BigDecimal("9"),
        "Hectare" to BigDecimal("107639.1")
    )

    val baseSqFt = remember(inputVal, selectedUnit) {
        val num = inputVal.toBigDecimalOrNull() ?: BigDecimal.ZERO
        val factor = sqFtPerUnit[selectedUnit] ?: BigDecimal.ONE
        num.multiply(factor)
    }

    val convertedValues = remember(baseSqFt) {
        units.associateWith { unit ->
            val factor = sqFtPerUnit[unit] ?: BigDecimal.ONE
            if (factor.compareTo(BigDecimal.ZERO) == 0) BigDecimal.ZERO
            else baseSqFt.divide(factor, 6, RoundingMode.HALF_UP)
        }
    }

    val totalAmount = remember(baseSqFt, ratePerUnit, selectedUnit) {
        val rate = ratePerUnit.toBigDecimalOrNull() ?: BigDecimal.ZERO
        val unitFactor = sqFtPerUnit[selectedUnit] ?: BigDecimal.ONE
        // Price per unit * number of units entered
        val num = inputVal.toBigDecimalOrNull() ?: BigDecimal.ZERO
        num.multiply(rate)
    }

    val indianFormat = DecimalFormat("#,##,###.##")

    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text("Haryana Land & Bigha Converter") },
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
                .padding(16.dp)
                .verticalScroll(rememberScrollState()),
            verticalArrangement = Arrangement.spacedBy(16.dp)
        ) {
            // Input Card
            Card(
                modifier = Modifier.fillMaxWidth(),
                colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.surfaceVariant)
            ) {
                Column(modifier = Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
                    Text("Enter Land Area", style = MaterialTheme.typography.titleMedium)
                    OutlinedTextField(
                        value = inputVal,
                        onValueChange = { inputVal = it },
                        label = { Text("Value") },
                        keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Number),
                        modifier = Modifier.fillMaxWidth()
                    )

                    // Unit selector dropdown/chips
                    Text("Select Unit", style = MaterialTheme.typography.bodyMedium)
                    androidx.compose.foundation.lazy.LazyRow(
                        horizontalArrangement = Arrangement.spacedBy(8.dp)
                    ) {
                        items(units.size) { index ->
                            val unit = units[index]
                            FilterChip(
                                selected = selectedUnit == unit,
                                onClick = { selectedUnit = unit },
                                label = { Text(unit) }
                            )
                        }
                    }
                }
            }

            // Price Calculation Card
            Card(
                modifier = Modifier.fillMaxWidth(),
                colors = CardDefaults.cardColors(containerColor = MaterialTheme.colorScheme.secondaryContainer)
            ) {
                Column(modifier = Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                    Text("Live Land Price Calculator (₹)", style = MaterialTheme.typography.titleMedium)
                    OutlinedTextField(
                        value = ratePerUnit,
                        onValueChange = { ratePerUnit = it },
                        label = { Text("Rate per $selectedUnit (₹)") },
                        keyboardOptions = KeyboardOptions(keyboardType = KeyboardType.Number),
                        modifier = Modifier.fillMaxWidth()
                    )
                    Text(
                        text = "Total Estimated Price: ₹ ${indianFormat.format(totalAmount)}",
                        style = MaterialTheme.typography.titleLarge,
                        color = MaterialTheme.colorScheme.onSecondaryContainer
                    )
                }
            }

            // Results Card
            Card(
                modifier = Modifier.fillMaxWidth()
            ) {
                Column(modifier = Modifier.padding(16.dp), verticalArrangement = Arrangement.spacedBy(8.dp)) {
                    Text("Converted Measurements", style = MaterialTheme.typography.titleMedium)
                    Divider()
                    units.forEach { unit ->
                        Row(
                            modifier = Modifier.fillMaxWidth(),
                            horizontalArrangement = Arrangement.SpaceBetween
                        ) {
                            Text(unit, style = MaterialTheme.typography.bodyLarge)
                            Text(
                                text = convertedValues[unit]?.setScale(4, RoundingMode.HALF_UP)?.stripTrailingZeros()?.toPlainString() ?: "0",
                                style = MaterialTheme.typography.bodyLarge
                            )
                        }
                    }
                }
            }
        }
    }
}
