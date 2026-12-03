package com.jaibir.aiapp

import android.content.Context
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
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.input.KeyboardType
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.datastore.preferences.core.edit
import androidx.datastore.preferences.core.stringPreferencesKey
import androidx.datastore.preferences.preferencesDataStore
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.map
import kotlinx.coroutines.launch
import java.math.BigDecimal
import java.math.RoundingMode
import java.text.DecimalFormat
import java.text.DecimalFormatSymbols
import java.util.Locale

// --- DATASTORE HELPERS FOR OFFLINE HISTORY ---
val Context.dataStore: androidx.datastore.preferences.core.Preferences<androidx.datastore.preferences.preferencesDataStore> by preferencesDataStore(name = "land_calc_prefs")

object HistoryManager {
    private val HISTORY_KEY = stringPreferencesKey("calculation_history")

    fun getHistoryFlow(context: Context): Flow<List<String>> {
        return context.dataStore.data.map { preferences ->
            val json = preferences[HISTORY_KEY] ?: ""
            if (json.isBlank()) emptyList() else json.split("|||")
        }
    }

    suspend fun addHistory(context: Context, entry: String) {
        context.dataStore.edit { preferences ->
            val currentJson = preferences[HISTORY_KEY] ?: ""
            val list = if (currentJson.isBlank()) mutableListOf() else currentJson.split("|||").toMutableList()
            list.add(0, entry)
            if (list.size > 20) list.removeAt(list.size - 1)
            preferences[HISTORY_KEY] = list.joinToString("|||")
        }
    }
}

// --- LAND UNIT CONVERSION ENGINE (Patwari Standards) ---
enum class LandUnit(val displayName: String, val sqFtMultiplier: BigDecimal) {
    SQ_FEET("Square Feet (sq.ft)", BigDecimal.ONE),
    SQ_YARD("Square Yards (Gaj)", BigDecimal("9")),
    MARLA("Marla (Haryana Standard)", BigDecimal("272.25")),
    KANAL("Kanal (20 Marla)", BigDecimal("5445")),
    ACRE("Acre / Killa (8 Kanal)", BigDecimal("43560")),
    HECTARE("Hectare", BigDecimal("107639.1")),
    KARAM_SQ("Square Karam (5.5ft x 5.5ft)", BigDecimal("30.25")),
    PUCCA_BIGHA("Pucca Bigha", BigDecimal("27225")),
    KACHHA_BIGHA("Kachha Bigha", BigDecimal("9075")),
    BISWA("Biswa