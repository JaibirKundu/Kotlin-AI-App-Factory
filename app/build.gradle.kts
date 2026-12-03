plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
    id("org.jetbrains.kotlin.plugin.compose")
}

android {
    testOptions { unitTests.isIncludeAndroidResources = true }
    namespace = "com.jaibir.aiapp"
    compileSdk = 35

    defaultConfig {
        applicationId = "com.jaibir.aiapp"
        minSdk = 24
        targetSdk =