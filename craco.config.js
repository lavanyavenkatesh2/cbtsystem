const webpack = require('webpack');

module.exports = {
    webpack: {
        configure: (webpackConfig) => {
            // Suppress "Critical dependency" warnings from @vladmandic/face-api
            // The face-api library uses dynamic requires internally which triggers this warning.
            // This is safe to suppress as the warning does not affect runtime behavior.
            webpackConfig.ignoreWarnings = [
                ...(webpackConfig.ignoreWarnings || []),
                {
                    module: /@vladmandic\/face-api/,
                    message: /Critical dependency/,
                },
            ];

            return webpackConfig;
        },
    },
};
